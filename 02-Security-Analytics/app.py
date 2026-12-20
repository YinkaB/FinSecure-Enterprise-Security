import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="FinSecure Security Dashboard",
    layout="wide"
)

st.title("FinSecure: Security Alert Dashboard")
st.caption("Fictional lab data")

# Load security alerts
file_path = Path(__file__).parent / "alerts.csv"
df = pd.read_csv(file_path)

# Create severity filter
severity = st.sidebar.multiselect(
    "Filter by severity",
    options=df["Severity"].unique(),
    default=df["Severity"].unique()
)

filtered = df[df["Severity"].isin(severity)]

# Calculate security metrics
total = len(filtered)

critical = len(
    filtered[filtered["Severity"] == "Critical"]
)

true_positives = len(
    filtered[
        filtered["Classification"] == "True Positive"
    ]
)

false_positives = len(
    filtered[
        filtered["Classification"] == "False Positive"
    ]
)

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", total)
col2.metric("Critical Alerts", critical)
col3.metric("True Positives", true_positives)
col4.metric("False Positives", false_positives)

# Display charts
st.subheader("Alerts by Severity")
st.bar_chart(filtered["Severity"].value_counts())

st.subheader("Alerts by Category")
st.bar_chart(filtered["Category"].value_counts())

st.subheader("Alert Classification")
st.bar_chart(
    filtered["Classification"].value_counts()
)

# Display incident records
st.subheader("Security Incident Records")
st.dataframe(filtered)

# Download security report
st.download_button(
    label="Download Security Report",
    data=filtered.to_csv(index=False),
    file_name="security_report.csv",
    mime="text/csv"
)