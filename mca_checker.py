import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "company_data.json")) as f:
    DATA = json.load(f)

KNOWN_LEGIT = {c["name"].lower(): c for c in DATA["legitimate_companies"]}
BLACKLISTED = {c["name"].lower(): c for c in DATA["blacklisted_sellers"]}

SUSPICIOUS_PATTERNS = [
    "quick seller", "fast money", "easy profit", "instant cash",
    "guaranteed returns", "no gst", "direct sell"
]

def check_mca(business_name: str) -> dict:
    name = business_name.strip().lower()

    # Blacklisted check
    for key, data in BLACKLISTED.items():
        if key in name or name in key:
            return {"found": False, "score": 0, "blacklisted": True,
                    "reason": f"Blacklisted seller — {data['reason']}"}

    # Known legit check
    for key, data in KNOWN_LEGIT.items():
        if key in name or name in key:
            return {"found": True, "score": 15, "cin": data["cin"],
                    "reason": "Found in MCA database"}

    # Suspicious name pattern
    if any(p in name for p in SUSPICIOUS_PATTERNS):
        return {"found": False, "score": 0,
                "reason": "Business name matches known fraud patterns"}

    # Unknown — partial credit
    return {"found": False, "score": 5,
            "reason": "Could not verify in MCA — unknown business"}
