import joblib
from sklearn.ensemble import RandomForestClassifier

# Each row = [PERSON, DATE, MONEY, ACCIDENT, POLICE, PATIENT_NAME, POLICY_NUMBER]
X = [
    [1,1,1,0,0,1,1],  # Auto-Approve ✅
    [1,1,0,0,0,1,1],  # Human review
    [1,0,1,0,0,1,1],  # Human review
    [0,1,1,0,0,1,1],  # Human review
    [1,1,1,1,0,1,1],  # Human review (accident)
    [1,1,1,0,1,1,1],  # Human review (police)
    [1,1,1,0,0,0,1],  # Human review (missing patient)
    [1,1,1,0,0,1,0],  # Human review (missing policy)
    [1,1,1,0,0,1,1],  # Auto-Approve ✅
    [1,1,1,1,1,1,1],  # Human review (accident + police)
]

y = [0,1,1,1,1,1,1,1,0,1]  # 0 = Auto-Approve, 1 = Human Review

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
joblib.dump(model, "claim_model.pkl")
print("✅ Model trained and saved to claim_model.pkl")
