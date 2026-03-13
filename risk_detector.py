critical_conditions = [
    "stroke",
    "heart attack",
    "myocardial infarction",
    "cardiac arrest",
    "sepsis",
    "cancer",
    "tumor"
]

def detect_risk(text):

    text = text.lower()

    for condition in critical_conditions:

        if condition in text:
            return "⚠ Critical condition detected. Immediate medical attention is recommended."

    return "No immediate critical condition detected."