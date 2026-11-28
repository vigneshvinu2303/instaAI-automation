
import os
import requests
from dotenv import load_dotenv
from ai_engine import generate_public_reply

load_dotenv("config/settings.env", override=True)

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
base = "https://graph.facebook.com/v26.0"

media_data = requests.get(
    f"{base}/{account_id}/media",
    params={"fields": "id", "limit": 1, "access_token": token},
    timeout=30
).json()

if "error" in media_data or not media_data.get("data"):
    print("Could not retrieve posts:", media_data)
    raise SystemExit

post_id = media_data["data"][0]["id"]

result = requests.get(
    f"{base}/{post_id}/comments",
    params={
        "fields": "id,text,username",
        "access_token": token
    },
    timeout=30
).json()

if "error" in result or not result.get("data"):
    print("Could not retrieve comments:", result)
    raise SystemExit

comment = result["data"][0]
reply = generate_public_reply(comment["text"])

print("\nComment:", comment["text"])
print("Username:", comment.get("username"))
print("Comment ID:", comment["id"])
print("AI reply:", reply)

print("\nThis is only a preview. Nothing has been published.")