
import os
import requests
from dotenv import load_dotenv

load_dotenv("config/settings.env", override=True)

account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

url = f"https://graph.facebook.com/v26.0/{account_id}/media"

response = requests.get(
    url,
    params={
        "fields": "id,caption,media_type,timestamp",
        "access_token": token
    },
    timeout=30
)

print("HTTP Status:", response.status_code)
print("Response:", response.text)