medical_dictionary = {
    "dyspnea": "difficulty breathing",
    "tachycardia": "fast heart rate",
    "myocardial infarction": "heart attack",
    "hypertension": "high blood pressure",
    "troponin": "a protein that indicates heart muscle damage",
    "ecg": "a heart monitoring test",
    "st elevation": "an abnormal heart signal that may indicate a heart problem",
    "stroke": "a condition where blood flow to the brain is blocked"
}

def simplify_report(report):

    report_lower = report.lower()

    explanations = []

    for term, meaning in medical_dictionary.items():

        if term in report_lower:
            explanations.append(f"{term} means {meaning}")

    if len(explanations) == 0:
        explanations.append("No complex medical terms were detected.")

    explanation_text = "\n".join(explanations)

    final_output = f"""
This report describes the patient's medical condition in technical language.

Simplified Explanation:

{explanation_text}

The patient should consult a healthcare professional for proper diagnosis and treatment.
"""

    return final_output