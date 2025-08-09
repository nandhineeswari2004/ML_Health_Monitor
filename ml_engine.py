import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    features = ["HeartRate", "OxygenLevel", "Temperature"]
    model = IsolationForest(contamination=0.1, random_state=42)
    df["Anomaly"] = model.fit_predict(df[features])
    return df
