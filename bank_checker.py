import re

# Valid IFSC format: 4 letters + 0 + 6 alphanumeric
IFSC_PATTERN = re.compile(r'^[A-Z]{4}0[A-Z0-9]{6}$')

# Known valid bank prefixes
KNOWN_BANKS = [
    "SBIN", "HDFC", "ICIC", "AXIS", "KKBK", "UTIB",
    "PUNB", "BKID", "BARB", "CNRB", "IOBA", "UBIN",
    "MAHB", "IDIB", "FDRL", "DCBL", "RATN", "YESB"
]

def check_bank(account_number: str, ifsc: str) -> dict:
    if not account_number or not ifsc:
        return {"valid": False, "score": 0, "reason": "Bank details missing"}

    ifsc = ifsc.strip().upper()
    account_number = account_number.strip()

    # IFSC format check
    if not IFSC_PATTERN.match(ifsc):
        return {"valid": False, "score": 0, "reason": "Invalid IFSC format"}

    # Bank prefix check
    bank_prefix = ifsc[:4]
    if bank_prefix not in KNOWN_BANKS:
        return {"valid": False, "score": 5,
                "reason": "Unknown bank — could not verify IFSC prefix"}

    # Account number length check (9-18 digits)
    if not account_number.isdigit() or not (9 <= len(account_number) <= 18):
        return {"valid": False, "score": 0, "reason": "Invalid account number format"}

    # Simulated penny drop verification
    # In production: call real penny drop API like Razorpay/Cashfree
    return {
        "valid": True,
        "score": 20,
        "bank": bank_prefix,
        "ifsc": ifsc,
        "reason": "Bank account verified — IFSC and account format valid"
    }
