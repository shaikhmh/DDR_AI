def analyze_observation(text):
    text_lower = text.lower()

    issue = "Not Available"
    cause = "Not Available"
    severity = "Low"
    recommendation = "Further inspection required"

    if "damp" in text_lower or "moisture" in text_lower:
        issue = "Moisture / Seepage"
        cause = "Possible water leakage or external wall crack"
        severity = "Medium"
        recommendation = "Check plumbing and waterproof affected area"

    elif "crack" in text_lower:
        issue = "Structural Crack"
        cause = "Possible structural stress or poor construction"
        severity = "High"
        recommendation = "Consult structural engineer immediately"

    elif "hot" in text_lower or "temperature" in text_lower:
        issue = "Thermal Anomaly"
        cause = "Possible electrical fault or insulation issue"
        severity = "Medium"
        recommendation = "Inspect electrical systems and insulation"

    return issue, cause, severity, recommendation