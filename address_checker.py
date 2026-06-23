import re
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "company_data.json")) as f:
    DATA = json.load(f)

HIGH_RISK_PINCODES = set(DATA.get("high_risk_pincodes", []))

# Valid Indian pincode: 6 digits, starts with 1-8
PINCODE_PATTERN = re.compile(r'^[1-8][0-9]{5}$')

def check_address(pincode: str, address: str = "") -> dict:
    if not pincode or not pincode.strip():
        return {"valid": False, "score": 0, "reason": "Address/pincode not provided"}

    pincode = pincode.strip()

    if not PINCODE_PATTERN.match(pincode):
        return {"valid": False, "score": 0, "reason": "Invalid pincode format"}

    # High risk zone check
    if pincode in HIGH_RISK_PINCODES:
        return {
            "valid": True,
            "score": 5,
            "risk_zone": "HIGH",
            "reason": "Pincode is in high fraud risk zone — needs manual review"
        }

    # Check for suspicious address patterns
    suspicious_address_words = [
        "fake", "test", "xyz", "abc123", "dummy", "na", "n/a", "not applicable"
    ]
    addr_lower = address.lower()
    if any(w in addr_lower for w in suspicious_address_words):
        return {
            "valid": False,
            "score": 0,
            "risk_zone": "CRITICAL",
            "reason": "Address appears to be fake or placeholder"
        }

    return {
        "valid": True,
        "score": 15,
        "risk_zone": "LOW",
        "reason": "Address and pincode valid"
    }
