import streamlit as st

st.title("HR Dashboard")

st.info("Employee metrics and charts")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Employees", "0")

with col2:
    st.metric("Pending Onboarding", "0")

with col3:
    st.metric("Complete Onboarding", "0")
