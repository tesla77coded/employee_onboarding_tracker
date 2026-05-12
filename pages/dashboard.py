import streamlit as st
from utils.helpers import load_employees

st.title("HR Dashboard")

df = load_employees()

total_employees = len(df)

pending_onboarding = len(df[df["status"] != "Completed"])

completed_onboarding = len(df[df["status"] == "Completed"])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Employees", total_employees)

with col2:
    st.metric("Pending Onboarding", pending_onboarding)

with col3:
    st.metric("Completed Onboarding", completed_onboarding)

st.subheader("Employee Records")

st.dataframe(df)
