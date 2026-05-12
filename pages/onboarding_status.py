import streamlit as st

st.title("Onboarding Status")

st.info("Employee Onboarding progress tracker")

employees = ["EMP001 - Rahul Sharma", "EMP002 - Priya Mehta", "EMP003 - Arjun Patel"]

selected_employees = st.selectbox("Select Employee", employees)

st.subheader("Onboarding Checklist")

st.checkbox("Offer Letter Sent")
st.checkbox("Documents Received")
st.checkbox("Background Verification Completed")
st.checkbox("Laptop Assigned")
st.checkbox("Email Created")
st.checkbox("Orientation Completed")
