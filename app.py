
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).lower()

    if not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    warning_signs = {
        "Urgency": [
            "urgent", "immediately", "act now",
            "within 24 hours"
        ],
        "Banking": [
            "bank account", "blocked account", "kyc",
            "suspended", "frozen", "freeze",
            "bank transaction"
        ],
        "OTP Theft": [
            "otp", "verification code",
            "share the code", "share your otp"
        ],
        "Money Scams": [
            "prize", "lottery", "cashback",
            "free money", "processing fee"
        ],
        "Suspicious Links": [
            "click here", "verify now", "claim now"
        ]
    }

    detected = []
    matched_categories = []

    for category, phrases in warning_signs.items():
        matches = [phrase for phrase in phrases if phrase in message]

        if matches:
            matched_categories.append(category)
            detected.extend(matches)

    # Score based on distinct warning categories
    score = min(100, len(matched_categories) * 25)

    if score >= 60:
        verdict = "HIGH RISK"
        explanation = "Multiple scam warning categories were detected."
        recommendation = (
            "Do not click links or share OTPs, PINs or passwords. "
            "Verify directly with your bank or official service."
        )

    elif score >= 25:
        verdict = "SUSPICIOUS"
        explanation = "Some scam warning signs were detected."
        recommendation = (
            "Be careful. Verify the sender through an official channel "
            "before taking any action."
        )

    else:
        verdict = "LOW RISK"
        explanation = "No known warning categories were detected."
        recommendation = (
            "No obvious warning signs were found. "
            "Still verify unexpected messages before trusting them."
        )

    return jsonify({
        "verdict": verdict,
        "score": score,
        "explanation": explanation,
        "warning_signs": detected,
        "categories": matched_categories,
        "recommendation": recommendation
    })


if __name__ == "__main__":
    app.run(debug=True)
