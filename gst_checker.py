import re
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "company_data.json")) as f:
    DATA = json.load(f)

KNOWN_GST = {c["gst"]: c["name"] for c in DATA["legitimate_companies"] if c.get("gst")}
GST_PATTERN = re.compile(r'^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$')

def check_gst(gst_number: str) -> dict:
    if not gst_number or not gst_number.strip():
        return {"valid": False, "score": 0, "reason": "No GST number provided"}

    gst = gst_number.strip().upper()

    if not GST_PATTERN.match(gst):
        return {"valid": False, "score": 0, "reason": "Invalid GST format — must be 15 characters"}

    if gst in KNOWN_GST:
        return {"valid": True, "score": 20, "company": KNOWN_GST[gst], "reason": "GST verified"}

    state_code = int(gst[:2])
    if 1 <= state_code <= 37:
        return {"valid": True, "score": 15, "reason": "GST format valid, state code confirmed"}

    return {"valid": False, "score": 0, "reason": "Invalid state code in GST"}
