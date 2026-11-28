
from dotenv import load_dotenv
import os
import requests

load_dotenv("config/settings.env", override=True)
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

url = "https://graph.facebook.com/v26.0/me/accounts"

r = requests.get(url, params={
    "fields": "id,name,instagram_business_account",
    "access_token": token
})

print("HTTP:", r.status_code)
print(r.text)