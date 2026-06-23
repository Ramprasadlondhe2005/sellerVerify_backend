import hashlib
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRAUD_KEYWORDS = json.load(open(os.path.join(BASE_DIR, "company_data.json")))["fraud_keywords"]

# Simulated device fingerprint DB
# In production: real DB with device IDs, IP history, registration attempts
SUSPICIOUS_DEVICES = {}
REGISTRATION_ATTEMPTS = {}

def check_behaviour(
    ip_address: str,
    device_id: str,
    phone_number: str,
    business_description: str = "",
    previous_accounts: int = 0
) -> dict:
    flags = []
    score = 15  # Start with full score, deduct for flags

    # 1 — Multiple accounts from same device/IP
    device_key = hashlib.md5(f"{ip_address}{device_id}".encode()).hexdigest()
    attempt_count = REGISTRATION_ATTEMPTS.get(device_key, 0) + 1
    REGISTRATION_ATTEMPTS[device_key] = attempt_count

    if attempt_count > 3:
        flags.append(f"Multiple registration attempts from same device ({attempt_count} attempts)")
        score -= 8

    # 2 — Previous accounts linked to same phone
    if previous_accounts > 2:
        flags.append(f"Phone number linked to {previous_accounts} previous accounts")
        score -= 5

    # 3 — Fraud keywords in business description
    desc_lower = business_description.lower()
    found_keywords = [kw for kw in FRAUD_KEYWORDS if kw in desc_lower]
    if found_keywords:
        flags.append(f"Suspicious keywords in description: {found_keywords}")
        score -= 5

    score = max(0, score)

    return {
        "score": score,
        "flags": flags,
        "attempt_count": attempt_count,
        "reason": "No suspicious behaviour detected" if not flags else f"{len(flags)} suspicious pattern(s) found"
    }
