def calculate_threat_score(prediction, confidence, risk_weight=1.0):
    # If activity is normal, threat is always low
    if prediction == 0:
        return 0.0, "Low"

    # Malicious activity → scale threat by confidence
    score = confidence * risk_weight * 100

    if score >= 70:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"

    return round(score, 2), level
