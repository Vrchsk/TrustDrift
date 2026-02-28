import streamlit as st
import pandas as pd
import math

st.set_page_config(page_title="TrustDrift", layout="wide")

st.title("🔐 TrustDrift")
st.subheader("Behavior-based Insider Trust Degradation Analyzer")

# Load data
data = pd.read_csv("access_logs.csv")

st.markdown("### 📄 Access Log Data")
st.dataframe(data)

report = []

for user in data["user"].unique():
    user_data = data[data["user"] == user]

    avg_login = user_data["login_hour"].mean()
    avg_access = user_data["access_count"].mean()
    avg_failed = user_data["failed_logins"].mean()

    latest = user_data.iloc[-1]

    score = 0
    reasons = []

    if abs(latest["login_hour"] - avg_login) > 6:
        score += 2
        reasons.append("Unusual login time")

    if latest["access_count"] > avg_access * 1.5:
        score += 2
        reasons.append("Abnormal resource access")

    if latest["failed_logins"] > avg_failed:
        score += 1
        reasons.append("Increase in failed logins")

    if score >= 4:
        risk = "HIGH"
    elif score >= 2:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    report.append({
        "User": user,
        "Risk Level": risk,
        "Trust Drift Score": score,
        "Explanation": ", ".join(reasons) if reasons else "Normal behavior"
    })

report_df = pd.DataFrame(report)

st.markdown("### 🚨 Insider Risk Assessment")
st.dataframe(report_df)

st.markdown("### 📊 Risk Summary")
col1, col2, col3 = st.columns(3)

col1.metric("High Risk Users", (report_df["Risk Level"] == "HIGH").sum())
col2.metric("Medium Risk Users", (report_df["Risk Level"] == "MEDIUM").sum())
col3.metric("Low Risk Users", (report_df["Risk Level"] == "LOW").sum())

st.markdown("---")
st.caption(
    "TrustDrift focuses on detecting gradual trust erosion in legitimate users "
    "instead of traditional attack-based detection."
)