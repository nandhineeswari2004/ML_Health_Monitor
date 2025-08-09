file_path = "data/patient_vitals.csv"

with open(file_path, "w") as file:
    file.write("PatientID,HeartRate,OxygenLevel,Temperature,BloodPressure,Timestamp\n")

print("✅ patient_vitals.csv has been reset.")
