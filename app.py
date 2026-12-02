
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    message = data.get("message", "").lower()

    if not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    warning_signs = {
        "urgent": ["urgent", "immediately", "act now", "within 24 hours"],
        "banking": ["bank account", "blocked account", "kyc", "suspended"],
        "otp": ["otp", "verification code", "share the code"],
        "money": ["prize", "lottery", "cashback", "free money"],
        "links": ["click here", "verify now", "claim now"]
    }

    detected = []

    for category, phrases in warning_signs.items():
        for phrase in phrases:
            if phrase in message:
                detected.append(phrase)

    score = len(detected)

    if score >= 3:
        verdict = "HIGH RISK"
        explanation = "Multiple scam warning signs were detected."
    elif score >= 1:
        verdict = "SUSPICIOUS"
        explanation = "Some suspicious words or phrases were detected."
    else:
        verdict = "NO OBVIOUS WARNING SIGNS"
        explanation = "No known warning phrases were detected. This does not guarantee the message is safe."

    return jsonify({
        "verdict": verdict,
        "explanation": explanation,
        "warning_signs": detected
    })


if __name__ == "__main__":
    app.run(debug=True)
