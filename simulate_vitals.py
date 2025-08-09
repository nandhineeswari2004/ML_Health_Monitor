# simulate_vitals.py
import csv
import random
import time
from datetime import datetime

file_path = "data/patient_vitals.csv"
ALERT_PATIENT_ID = "P2286"  # Homecare patient

while True:
    patient_id = random.choice([ALERT_PATIENT_ID, f"P{random.randint(1000, 9999)}"])

    if random.randint(1, 6) == 1:
        # Emergency
        heart_rate = random.randint(120, 160)
        oxygen = random.randint(70, 85)
        temp = round(random.uniform(39.0, 41.0), 1)
        bp = random.choice(["160/100", "180/120", "90/60"])
    else:
        heart_rate = random.randint(70, 100)
        oxygen = random.randint(95, 100)
        temp = round(random.uniform(36.5, 37.5), 1)
        bp = random.choice(["120/80", "110/70", "130/85"])

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([patient_id, heart_rate, oxygen, temp, bp, timestamp])

    print(f"Inserted vitals for {patient_id}")
    time.sleep(5)
