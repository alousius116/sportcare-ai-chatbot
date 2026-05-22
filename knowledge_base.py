def analyze_injury(body_part, activity, severity):
    body_part = body_part.lower()
    activity = activity.lower()
    severity = severity.lower()

    emergency_words = ["cannot walk", "can't walk", "cannot move", "numb", "bleeding", "broken", "severe swelling"]

    if any(word in body_part or word in activity or word in severity for word in emergency_words):
        return """
⚠️ Emergency Warning

Your symptoms may need urgent medical attention.

Recommended Action:
- Stop all physical activity immediately.
- Do not force movement.
- Ask someone for help if needed.
- Visit a clinic or hospital as soon as possible.

Disclaimer: This system provides basic guidance only and is not a medical diagnosis.
"""

    if "knee" in body_part and ("run" in activity or "jog" in activity):
        condition = "Runner's Knee"
        advice = [
            "Stop running temporarily.",
            "Apply ice for 15–20 minutes.",
            "Rest for 2–3 days.",
            "Do light stretching only when pain reduces."
        ]

    elif "shoulder" in body_part and ("gym" in activity or "bench" in activity or "press" in activity):
        condition = "Shoulder Muscle Strain"
        advice = [
            "Avoid upper body workouts temporarily.",
            "Apply ice if pain is strong.",
            "Do not continue bench press until recovery.",
            "Warm up properly before future workouts."
        ]

    elif "ankle" in body_part and ("football" in activity or "twist" in activity or "jump" in activity or "basketball" in activity):
        condition = "Ankle Sprain"
        advice = [
            "Use R.I.C.E method: Rest, Ice, Compression, Elevation.",
            "Avoid walking too much.",
            "Use ankle support if needed."
        ]

    elif "back" in body_part and ("lift" in activity or "deadlift" in activity or "gym" in activity):
        condition = "Lower Back Strain"
        advice = [
            "Stop heavy lifting immediately.",
            "Rest and avoid bending.",
            "Use proper lifting posture next time."
        ]

    elif "wrist" in body_part and ("badminton" in activity or "push" in activity or "gym" in activity):
        condition = "Wrist Overuse Injury"
        advice = [
            "Rest your wrist.",
            "Use wrist support.",
            "Avoid repetitive wrist movement temporarily."
        ]

    elif "shin" in body_part and ("run" in activity or "jog" in activity):
        condition = "Shin Splints"
        advice = [
            "Reduce running intensity.",
            "Apply ice after activity.",
            "Use proper running shoes.",
            "Avoid hard surfaces temporarily."
        ]

    elif "neck" in body_part and ("gym" in activity or "lifting" in activity or "bad posture" in activity):
        condition = "Neck Strain"
        advice = [
            "Rest your neck.",
            "Avoid heavy shoulder exercises.",
            "Use gentle neck stretching.",
            "Check your posture during exercise."
        ]

    elif "calf" in body_part and ("run" in activity or "football" in activity or "basketball" in activity):
        condition = "Calf Strain"
        advice = [
            "Stop sprinting or jumping activities.",
            "Apply ice.",
            "Rest until walking feels normal.",
            "Stretch gently after pain reduces."
        ]

    else:
        condition = "General Sports Injury"
        advice = [
            "Rest the injured area.",
            "Avoid the activity that caused the pain.",
            "Apply ice if there is swelling.",
            "Monitor the pain for 24–48 hours."
        ]

    if "severe" in severity:
        advice.append("Because the pain is severe, please seek medical help as soon as possible.")
    elif "moderate" in severity:
        advice.append("If pain continues for more than 3 days, consult a doctor.")
    else:
        advice.append("If symptoms get worse, stop exercising and get medical advice.")

    response = f"Possible Condition: {condition}\n\nRecommended Advice:\n"
    for item in advice:
        response += f"- {item}\n"

    response += "\nDisclaimer: This system provides basic fitness guidance only and is not a medical diagnosis."

    return response