from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import json
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from ai_decision import ai_decision
from threat_score import calculate_threat_score
from feature_extractors.network import extract_network_features
from feature_extractors.url import analyze_url
app = Flask(__name__)
CORS(app)
model = joblib.load("model/ids_model.pkl")
with open("model/feature_columns.json", "r") as f:
    feature_columns = json.load(f)
@app.route("/analyze", methods=["POST"])
def analyze():
    payload = request.get_json()
    if payload is None:
        return jsonify({"error": "Invalid JSON"}), 400
    # AUTO-DETECT URL
    if "url" in payload:
        domain = "url"
        url = payload.get("url", "")

        prediction, confidence = analyze_url(url)

        threat_score, threat_level = calculate_threat_score(
            prediction, confidence, risk_weight=1.2
        )

        _, description = ai_decision(prediction, confidence)

        return jsonify({
            "domain": domain,
            "prediction": prediction,
            "confidence": confidence,
            "threat_score": threat_score,
            "threat_level": threat_level,
            "description": description
        })

    # NETWORK (fallback)
    else:
        domain = "network"
        data = payload

        features = extract_network_features(data, feature_columns)
        prediction = int(model.predict(features)[0])
        confidence = float(model.predict_proba(features)[0][prediction])

        threat_score, threat_level = calculate_threat_score(
            prediction, confidence
        )

        _, description = ai_decision(prediction, confidence)

        return jsonify({
            "domain": domain,
            "prediction": prediction,
            "confidence": round(confidence, 2),
            "threat_score": threat_score,
            "threat_level": threat_level,
            "description": description
        })


if __name__ == "__main__":
    app.run(debug=True)
