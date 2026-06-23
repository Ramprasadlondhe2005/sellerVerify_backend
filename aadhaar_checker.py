import re

# Aadhaar: 12 digits, cannot start with 0 or 1
AADHAAR_PATTERN = re.compile(r'^[2-9][0-9]{11}$')

# Simulated blacklisted Aadhaar numbers (in production: real blacklist DB)
BLACKLISTED_AADHAAR = [
    "999999999999",
    "111111111111",
    "000000000000"
]

def check_aadhaar(aadhaar: str) -> dict:
    if not aadhaar or not aadhaar.strip():
        return {"valid": False, "score": 0, "reason": "Aadhaar number not provided"}

    # Remove spaces if formatted as XXXX XXXX XXXX
    aadhaar_clean = aadhaar.replace(" ", "").strip()

    if not AADHAAR_PATTERN.match(aadhaar_clean):
        return {"valid": False, "score": 0,
                "reason": "Invalid Aadhaar format — must be 12 digits, cannot start with 0 or 1"}

    if aadhaar_clean in BLACKLISTED_AADHAAR:
        return {"valid": False, "score": 0,
                "reason": "Aadhaar number is blacklisted — associated with previous fraud"}

    return {
        "valid": True,
        "score": 15,
        "reason": "Aadhaar format valid and not blacklisted"
    }
