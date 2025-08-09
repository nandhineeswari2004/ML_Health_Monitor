# app.py
import streamlit as st
import pandas as pd
import os
import time
import joblib
import hashlib
from sklearn.ensemble import IsolationForest
from streamlit_autorefresh import st_autorefresh

# ------------------ CONFIG ------------------
st.set_page_config(page_title="Patient Vitals Monitor", layout="wide")
DATA_PATH = "data/patient_vitals.csv"
MODEL_PATH = "model.pkl"
REFRESH_EVERY = 10  # seconds

# ------------------ USER CREDENTIALS ------------------
users = {
    "admin": "admin123",
    "nurse": "nurse123",
    "doctor": "doc456"
}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

hashed_users = {u: hash_password(pw) for u, pw in users.items()}

# ------------------ SESSION LOGIN ------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

if not st.session_state.logged_in:
    st.title("🔐 Login to Patient Vitals Monitor")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            if username in hashed_users and hash_password(password) == hashed_users[username]:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success(f"Welcome, {username.capitalize()}! Redirecting...")
                time.sleep(1)
                st.rerun()
            else:
                st.error("❌ Invalid username or password.")

# ------------------ MAIN APP ------------------
if st.session_state.logged_in:
    st.title("🩺 Real-Time Patient Vitals Monitoring (ML-Based)")
    st.markdown(f"🔁 Auto-refresh every **{REFRESH_EVERY} seconds**")
    st.info(f"Logged in as: **{st.session_state.username.capitalize()}**")

    # ✅ Auto-refresh
    st_autorefresh(interval=REFRESH_EVERY * 1000, key="refresh")

    if not os.path.exists(DATA_PATH):
        st.error(f"❌ Data file not found: {DATA_PATH}")
        st.stop()

    df = pd.read_csv(DATA_PATH)
    if df.empty:
        st.warning("⚠️ The vitals data is empty.")
        st.stop()

    df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors='coerce')

    if "BloodPressure" in df.columns:
        bp = df["BloodPressure"].str.split("/", expand=True)
        df["SystolicBP"] = pd.to_numeric(bp[0], errors='coerce')
        df["DiastolicBP"] = pd.to_numeric(bp[1], errors='coerce')

    def train_model(data):
        try:
            features = data.drop(columns=["PatientID", "Timestamp", "BloodPressure"], errors='ignore')
            model = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
            model.fit(features)
            joblib.dump(model, MODEL_PATH)
            return model
        except Exception as e:
            st.error(f"Model training failed: {e}")
            st.stop()

    model = train_model(df)

    latest_df = df.tail(10).copy()
    features = latest_df.drop(columns=["PatientID", "Timestamp", "BloodPressure"], errors='ignore')

    try:
        preds = model.predict(features)
        latest_df["Anomaly"] = preds
    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
        st.stop()

    def highlight(val):
        return 'background-color: #ffcccc; color: red; font-weight: bold' if val == -1 else ''

    st.subheader("📊 Latest Patient Vitals")
    st.dataframe(latest_df.style.applymap(highlight, subset=["Anomaly"]), use_container_width=True)

    anomalies = latest_df[latest_df["Anomaly"] == -1]
    if not anomalies.empty:
        st.subheader("🚨 Abnormal Vitals Detected")
        st.dataframe(anomalies, use_container_width=True)
    else:
        st.success("✅ No abnormalities in latest vitals.")

    
    # ------------------ 📈 VITALS TREND (ONE PATIENT ONLY) ------------------
    st.subheader("📈 Vitals Trend for Selected Patient")

    unique_patients = df["PatientID"].unique().tolist()
    selected_patient = st.selectbox("🔍 Select a patient ID", unique_patients)

    if selected_patient:
        patient_df = df[df["PatientID"] == selected_patient].sort_values("Timestamp")

        if not patient_df.empty:
            patient_df = patient_df.dropna(subset=["HeartRate", "OxygenLevel", "Temperature", "SystolicBP", "DiastolicBP"])
            st.write(f"📅 Showing vitals trend for **Patient {selected_patient}**")

            st.line_chart(patient_df.set_index("Timestamp")[["HeartRate"]], height=200)
            st.line_chart(patient_df.set_index("Timestamp")[["OxygenLevel"]], height=200)
            st.line_chart(patient_df.set_index("Timestamp")[["Temperature"]], height=200)
            st.line_chart(patient_df.set_index("Timestamp")[["SystolicBP", "DiastolicBP"]], height=250)
        else:
            st.warning("⚠️ No data available for the selected patient.")
