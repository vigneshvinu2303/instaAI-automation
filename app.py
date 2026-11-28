
import os
import hmac
import hashlib
import threading
import requests

from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

from ai_engine import generate_public_reply, generate_dm_reply
from database import (
    save_comment,
    get_all_comments,
    claim_instagram_comment,
    update_instagram_comment,
    fail_instagram_comment
)

# Load configuration
load_dotenv("config/settings.env", override=True)

app = Flask(__name__)

GRAPH_VERSION = "v26.0"
GRAPH_BASE = f"https://graph.facebook.com/{GRAPH_VERSION}"


# -----------------------------------------
# HOME AND DASHBOARD
# -----------------------------------------

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", comments=get_all_comments())


@app.route("/dashboard", methods=["GET"])
def dashboard():
    return render_template("index.html", comments=get_all_comments())


# -----------------------------------------
# MANUAL AI REPLY GENERATION
# -----------------------------------------

@app.route("/generate-reply", methods=["POST"])
def generate_comment_reply():

    data = request.get_json(silent=True) or {}
    comment = data.get("comment", "").strip()

    if not comment:
        return jsonify({"error": "Comment is required"}), 400

    public_reply = generate_public_reply(comment)

    if public_reply.startswith("AI service error:"):
        return jsonify({"error": public_reply}), 503

    private_dm = generate_dm_reply(comment)

    if private_dm.startswith("AI service error:"):
        return jsonify({"error": private_dm}), 503

    save_comment(comment, public_reply, private_dm)

    return jsonify({
        "original_comment": comment,
        "public_reply": public_reply,
        "private_dm": private_dm,
        "status": "success"
    }), 200


# -----------------------------------------
# VIEW SAVED COMMENTS
# -----------------------------------------

@app.route("/comments", methods=["GET"])
def comments():
    return jsonify(get_all_comments())


# -----------------------------------------
# META WEBHOOK VERIFICATION
# -----------------------------------------

@app.route("/webhook", methods=["GET"])
def verify_webhook():

    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    expected_token = os.getenv("WEBHOOK_VERIFY_TOKEN")

    if (
        mode == "subscribe"
        and expected_token
        and token == expected_token
        and challenge
    ):
        print("Meta webhook verification successful")
        return challenge, 200

    return "Webhook verification failed", 403


# -----------------------------------------
# VERIFY META SIGNATURE
# -----------------------------------------

def verify_meta_signature(raw_body):

    app_secret = os.getenv("META_APP_SECRET")
    signature = request.headers.get("X-Hub-Signature-256", "")

    if not app_secret or not signature.startswith("sha256="):
        return False

    expected_signature = "sha256=" + hmac.new(
        app_secret.encode("utf-8"),
        raw_body,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(expected_signature, signature)


# -----------------------------------------
# PROCESS ONE INSTAGRAM COMMENT
# -----------------------------------------

def process_instagram_comment(event):

    comment_id = event["comment_id"]
    comment_text = event["text"]
    media_id = event["media_id"]
    username = event.get("username", "")

    # Reserve comment ID before doing any work.
    # Duplicate webhook deliveries will be ignored.
    claimed = claim_instagram_comment(
        comment_id,
        comment_text,
        media_id,
        username
    )

    if not claimed:
        print("Duplicate comment ignored:", comment_id)
        return

    try:

        print("Generating AI reply for:", comment_id)

        reply = generate_public_reply(comment_text)

        if not reply or reply.startswith("AI service error:"):
            raise RuntimeError("AI reply generation failed")

        token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

        if not token:
            raise RuntimeError("Instagram access token is missing")

        # Publish public Instagram comment reply.
        response = requests.post(
            f"{GRAPH_BASE}/{comment_id}/replies",
            data={
                "message": reply,
                "access_token": token
            },
            timeout=30
        )

        result = response.json()

        if response.status_code != 200 or not result.get("id"):
            raise RuntimeError(
                f"Instagram API error: {result}"
            )

        update_instagram_comment(
            comment_id,
            reply,
            "",
            "replied"
        )

        print("PUBLIC REPLY PUBLISHED")
        print("Comment ID:", comment_id)
        print("Reply:", reply)
        print("Instagram reply ID:", result["id"])

    except Exception as error:

        fail_instagram_comment(comment_id)

        print("AUTOMATIC REPLY FAILED")
        print("Comment ID:", comment_id)
        print("Error:", str(error))


# -----------------------------------------
# RECEIVE INSTAGRAM WEBHOOK EVENTS
# -----------------------------------------

@app.route("/webhook", methods=["POST"])
def receive_webhook():

    raw_body = request.get_data(cache=True)

    # Reject requests that do not have a valid Meta signature.
    if not verify_meta_signature(raw_body):
        print("Invalid webhook signature")
        return jsonify({"error": "Invalid signature"}), 403

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    if data.get("object") != "instagram":
        return jsonify({"status": "ignored"}), 200

    account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
    own_username = os.getenv("INSTAGRAM_USERNAME", "").lower()

    if not account_id:
        print("Instagram account ID is missing")
        return jsonify({"error": "Account ID missing"}), 500

    for entry in data.get("entry", []):

        # Ignore test events and events for other accounts.
        if str(entry.get("id")) != account_id:
            print("Event for another account ignored")
            continue

        for change in entry.get("changes", []):

            if change.get("field") != "comments":
                continue

            value = change.get("value", {})

            comment_id = value.get("id")
            comment_text = value.get("text", "").strip()

            media = value.get("media", {})
            media_id = media.get("id")

            author = value.get("from", {})
            username = author.get("username", "")

            # Ignore incomplete events.
            if not comment_id or not comment_text or not media_id:
                continue

            # Ignore replies to comments to prevent reply loops.
            if value.get("parent_id"):
                print("Nested comment ignored:", comment_id)
                continue

            # Ignore comments made by our own account.
            if (
                username
                and own_username
                and username.lower() == own_username
            ):
                continue

            event = {
                "comment_id": str(comment_id),
                "text": comment_text,
                "media_id": str(media_id),
                "username": username
            }

            # Run Ollama and the publishing request in the background.
            worker = threading.Thread(
                target=process_instagram_comment,
                args=(event,),
                daemon=True
            )
            worker.start()

    # Acknowledge the webhook without waiting for Ollama.
    return jsonify({"status": "accepted"}), 200


# -----------------------------------------
# START APPLICATION
# -----------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
