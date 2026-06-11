from flask import Flask, render_template, request

app = Flask(__name__)

SUSPICIOUS_WORDS = [
    "urgent", "verify", "password", "bank", "account",
    "login", "click here", "suspend", "limited", "confirm",
    "winner", "prize", "free"
]

def analyze_email(text):
    score = 0
    found = []
    text_l = text.lower()

    for w in SUSPICIOUS_WORDS:
        if w in text_l:
            score += 8
            found.append(w)

    # extra risk signals
    if "http" in text_l:
        score += 15
    if "@" in text_l:
        score += 10

    score = min(score, 100)

    if score >= 70:
        risk = "HIGH"
    elif score >= 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return score, risk, found


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        text = request.form["email"]
        score, risk, words = analyze_email(text)

        result = {
            "score": score,
            "risk": risk,
            "words": words
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)