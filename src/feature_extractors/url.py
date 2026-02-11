import re

def analyze_url(url):
    score = 0.0

    if url.startswith("http://"):
        score += 0.2

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 0.4

    if "login" in url.lower():
        score += 0.2

    prediction = 1 if score >= 0.6 else 0
    confidence = round(score, 2)

    return prediction, confidence
