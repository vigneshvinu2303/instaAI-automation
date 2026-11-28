from dotenv import load_dotenv
import os
import requests

load_dotenv("config/settings.env", override=True)
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

r = requests.get(
    "https://graph.facebook.com/v26.0/me/permissions",
    params={"access_token": token},
    timeout=30
)

print("HTTP:", r.status_code)
print("Permissions:", r.text)