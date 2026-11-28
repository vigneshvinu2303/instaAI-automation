
import os
import requests
from dotenv import load_dotenv

load_dotenv("config/settings.env", override=True)

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

r = requests.get(
    "https://graph.facebook.com/v26.0/17841437318716806",
    params={
        "fields": "id,username",
        "access_token": token
    },
    timeout=30
)

print("HTTP:", r.status_code)
print("Response:", r.text)
