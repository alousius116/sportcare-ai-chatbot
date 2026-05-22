from flask import Flask, render_template, request, jsonify, session
from knowledge_base import analyze_injury

app = Flask(__name__)
app.secret_key = "sportcare_secret_key"


@app.route("/")
def home():
    session.clear()
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if user_message.lower() in ["restart", "reset", "start over"]:
        session.clear()
        session["step"] = "body_part"
        return jsonify({
            "reply": "Consultation restarted. Which body part is painful?"
        })

    if "step" not in session:
        session["step"] = "body_part"
        return jsonify({
            "reply": "Which body part is painful? Example: knee, shoulder, ankle, back, wrist, shin, neck, calf."
        })

    elif session["step"] == "body_part":
        session["body_part"] = user_message
        session["step"] = "activity"
        return jsonify({
            "reply": "What activity caused the pain? Example: running, gym, football, badminton, lifting."
        })

    elif session["step"] == "activity":
        session["activity"] = user_message
        session["step"] = "severity"
        return jsonify({
            "reply": "How severe is the pain? Please type mild, moderate, or severe."
        })

    elif session["step"] == "severity":
        body_part = session.get("body_part", "")
        activity = session.get("activity", "")
        severity = user_message

        response = analyze_injury(body_part, activity, severity)

        session.clear()

        return jsonify({
            "reply": response + "\n\nType any message to start a new consultation."
        })


if __name__ == "__main__":
    app.run(debug=True)