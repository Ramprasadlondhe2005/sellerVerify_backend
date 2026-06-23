def get_verdict(gst_score, mca_score, bank_score, aadhaar_score,
                behaviour_score, address_score) -> dict:

    total = gst_score + mca_score + bank_score + aadhaar_score + behaviour_score + address_score
    max_score = 100

    # Risk category — innovative addition vs VerifyIn
    if total >= 85:
        risk_level = "MINIMAL"
        risk_color = "#22C97A"
    elif total >= 70:
        risk_level = "LOW"
        risk_color = "#22C97A"
    elif total >= 55:
        risk_level = "MEDIUM"
        risk_color = "#F5A623"
    elif total >= 40:
        risk_level = "HIGH"
        risk_color = "#FF6B35"
    else:
        risk_level = "CRITICAL"
        risk_color = "#F05252"

    # Verdict
    if total >= 70:
        verdict = "VERIFIED"
        action = "allow"
        badge = "✓"
        message = "Seller passed all verification checks. Allowed to list products."
    elif total >= 40:
        verdict = "NEEDS REVIEW"
        action = "review"
        badge = "?"
        message = "Some checks failed. Manual review required before allowing listings."
    else:
        verdict = "BLOCKED"
        action = "block"
        badge = "✗"
        message = "Multiple checks failed. Seller registration denied."

    # Reasons
    reasons = []
    if gst_score < 15:
        reasons.append("GST number invalid or missing")
    if mca_score < 10:
        reasons.append("Business not found in MCA or blacklisted")
    if bank_score < 15:
        reasons.append("Bank account verification failed")
    if aadhaar_score < 10:
        reasons.append("Aadhaar number invalid or blacklisted")
    if behaviour_score < 10:
        reasons.append("Suspicious behaviour patterns detected")
    if address_score < 10:
        reasons.append("Address appears fake or in high-risk zone")

    return {
        "total_score": total,
        "max_score": max_score,
        "verdict": verdict,
        "badge": badge,
        "action": action,
        "risk_level": risk_level,
        "risk_color": risk_color,
        "message": message,
        "reasons": reasons,
        "score_breakdown": {
            "gst":       {"score": gst_score,       "max": 20},
            "mca":       {"score": mca_score,        "max": 15},
            "bank":      {"score": bank_score,       "max": 20},
            "aadhaar":   {"score": aadhaar_score,    "max": 15},
            "behaviour": {"score": behaviour_score,  "max": 15},
            "address":   {"score": address_score,    "max": 15},
        }
    }
