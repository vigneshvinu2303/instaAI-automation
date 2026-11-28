from dotenv import load_dotenv
import os
import requests

load_dotenv("config/settings.env", override=True)

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

if not token:
    print("ERROR: Instagram token not found")
else:
    response = requests.get(
        "https://graph.facebook.com/v26.0/me",
        params={
            "fields": "id,name",
            "access_token": token
        },
        timeout=30
    )

    print("HTTP Status:", response.status_code)
    print("Response:", response.text)