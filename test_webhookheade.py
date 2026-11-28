

import os
import hmac
import hashlib
import json
from dotenv import load_dotenv
from app import app

load_dotenv("config/settings.env", override=True)
secret = os.getenv("META_APP_SECRET")

payload = json.dumps({"object": "page"}).encode()

signature = "sha256=" + hmac.new(
    secret.encode(),
    payload,
    hashlib.sha256
).hexdigest()

client = app.test_client()

response = client.post(
    "/webhook",
    data=payload,
    content_type="application/json",
    headers={"X-Hub-Signature-256": signature}
)

print("Valid signature status:", response.status_code)
print("Response:", response.text)
