
import os
import hmac
import hashlib
import json
from dotenv import load_dotenv
from app import app

load_dotenv("config/settings.env", override=True)
secret = os.getenv("META_APP_SECRET")

if not secret:
    print("META_APP_SECRET is missing.")
    raise SystemExit

payload = json.dumps({"object": "page"}).encode()

signature = "sha256=" + hmac.new(
    secret.encode(),
    payload,
    hashlib.sha256
).hexdigest()

client = app.test_client()

valid = client.post(
    "/webhook",
    data=payload,
    headers={"X-Hub-Signature-256": signature}
)

invalid = client.post(
    "/webhook",
    data=payload,
    headers={"X-Hub-Signature-256": "sha256=invalid"}
)

print("Valid signature status:", valid.status_code)
print("Invalid signature status:", invalid.status_code)
