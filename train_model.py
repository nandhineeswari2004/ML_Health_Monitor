# train_model.py
import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest

data = pd.read_csv("data/patient_vitals.csv")
bp_split = data["BloodPressure"].str.split("/", expand=True)
data["SystolicBP"] = pd.to_numeric(bp_split[0], errors='coerce')
data["DiastolicBP"] = pd.to_numeric(bp_split[1], errors='coerce')

features = data.drop(columns=["PatientID", "Timestamp", "BloodPressure"], errors='ignore')
model = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
model.fit(features)

joblib.dump(model, "model.pkl")
print("✅ Model trained and saved.")
