
import os
import requests
from dotenv import load_dotenv
from ai_engine import generate_public_reply

load_dotenv("config/settings.env", override=True)

account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
base = "https://graph.facebook.com/v26.0"

media = requests.get(
    f"{base}/{account_id}/media",
    params={"fields": "id", "limit": 1, "access_token": token},
    timeout=30
).json()["data"]

post_id = media[0]["id"]

comments = requests.get(
    f"{base}/{post_id}/comments",
    params={
        "fields": "id,text,username",
        "access_token": token
    },
    timeout=30
).json()["data"]

if not comments:
    print("No comments found.")
    raise SystemExit

comment = comments[0]["text"]
print("Original comment:", comment)

reply = generate_public_reply(comment)
print("AI-generated reply:", reply)