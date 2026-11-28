
import os
import requests
from dotenv import load_dotenv

load_dotenv("config/settings.env", override=True)

account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
base = "https://graph.facebook.com/v26.0"

media_response = requests.get(
    f"{base}/{account_id}/media",
    params={
        "fields": "id,caption",
        "limit": 1,
        "access_token": token
    },
    timeout=30
)

print("Media status:", media_response.status_code)

media = media_response.json().get("data", [])

if not media:
    print("No published post found.")
    raise SystemExit

post_id = media[0]["id"]
print("Latest post ID:", post_id)

comments_response = requests.get(
    f"{base}/{post_id}/comments",
    params={
        "fields": "id,text,username,timestamp",
        "access_token": token
    },
    timeout=30
)

print("Comments status:", comments_response.status_code)
print("Comments:", comments_response.text)
