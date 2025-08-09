def generate_alert(row):
    return f"🚨 ALERT: Abnormal HR: {row['HeartRate']} bpm, Temp: {row['Temperature']}°F, O2: {row['OxygenLevel']}%, BP: {row.BloodPressure}"
