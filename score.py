import joblib
import os

def get_rule_based_score(entities, text, fields=None):
    score = 0
    if not text or not any(entities.values()):
        return 5

    if not (entities.get("PERSON") or (fields and fields.get("patient_name"))):
        score += 1
    if not (entities.get("DATE") or (fields and fields.get("date_of_birth"))):
        score += 1
    if not (entities.get("MONEY") or "$" in text or "amount" in text.lower()):
        score += 1
    if "accident" in text.lower():
        score += 1
    if "police" in text.lower():
        score += 1

    return score

def ml_predict(entities, text, fields=None):
    if not os.path.exists("claim_model.pkl"):
        print("⚠️ Model not found")
        return 1
    try:
        model = joblib.load("claim_model.pkl")
        x = [[
            int(bool(entities.get("PERSON"))),
            int(bool(entities.get("DATE"))),
            int(bool(entities.get("MONEY"))),
            int("accident" in text.lower()),
            int("police" in text.lower()),
            int(bool(fields.get("patient_name", "").strip())),
            int(bool(fields.get("policy_number", "").strip()))
        ]]
        return model.predict(x)[0]
    except Exception as e:
        print("❌ ML prediction failed:", e)
        return 1
