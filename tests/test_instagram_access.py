import os
import requests
from dotenv import load_dotenv

load_dotenv("config/settings.env", override=True)

account_id = input("Enter your Instagram Account ID: ").strip()
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

url = f"https://graph.facebook.com/v26.0/{account_id}"
response = requests.get(
    url,
    params={"fields": "id,username", "access_token": token},
    timeout=30
)

print("HTTP Status:", response.status_code)
print("Response:", response.text)
