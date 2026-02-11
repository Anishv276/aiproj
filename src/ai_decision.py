def ai_decision(prediction, confidence):
    if prediction == 1 and confidence >= 0.85:
        return "High", "Strong indicators of malicious behavior detected"
    elif prediction == 1:
        return "Medium", "Potential intrusion detected"
    else:
        return "Low", "Activity appears normal"
