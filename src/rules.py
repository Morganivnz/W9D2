def normalize_symptoms(value):
    """Normalize symptoms input into 'yes' or 'no' or None."""
    if value is None:
        return None
    s = str(value).strip().lower()
    if s in ("y", "yes", "true", "1"):
        return "yes"
    if s in ("n", "no", "false", "0"):
        return "no"
    return None


def assess_diabetes_risk(age, a1c, symptoms):
    """
    Pure function: inputs in, result out.
    Guard clauses + normalization + safe default.
    """
    # Guard: missing
    if age is None or a1c is None or symptoms is None:
        return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}

    # Guard: age
    try:
        age_int = int(age)
        if age_int < 0:
            return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}
    except (ValueError, TypeError):
        return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}

    # Guard: a1c
    try:
        a1c_val = float(a1c)
        if a1c_val < 3.0 or a1c_val > 20.0:
            return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}
    except (ValueError, TypeError):
        return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}

    # Normalize symptoms
    sym = normalize_symptoms(symptoms)
    if sym not in ("yes", "no"):
        return {"label": "unknown", "message": "Unable to assess: provide valid age, a1c, symptoms."}

    # Rules (decision table)
    if age_int >= 18 and a1c_val >= 6.5:
        return {"label": "high", "message": "High risk: diabetes likely. Recommend clinician follow-up."}

    if 5.7 <= a1c_val <= 6.4 and sym == "yes":
        return {"label": "moderate", "message": "Moderate risk: prediabetes + symptoms. Recommend testing soon."}

    if 5.7 <= a1c_val <= 6.4 and sym == "no":
        return {"label": "moderate", "message": "Moderate risk: prediabetes range. Recommend lifestyle + recheck."}

    if a1c_val < 5.7 and sym == "yes":
        return {"label": "watch", "message": "Symptoms present but A1C not elevated. Recommend check glucose/other causes."}

    return {"label": "low", "message": "Low risk from A1C. Maintain healthy habits and routine screening."}
