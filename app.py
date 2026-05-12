import streamlit as st

st.set_page_config(
    page_title="Employee Onboarding Tracker", page_icon="📋", layout="wide"
)

st.title("Employee Onboarding Tracker")

st.markdown("""
A simple HR Operations tool built using Streamlit and Python
to manage employee onboarding workflows and onboarding status tracking.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Core Features")

    st.markdown("""
    - Add New Employees
    - Track Onboarding Progress
    - Monitor Pending Tasks
    - Department-wise Analytics
    - HR Dashboard Reporting
    """)

with col2:
    st.subheader("Technology Used")

    st.markdown("""
    - Python
    - Streamlit
    - Pandas
    - Plotly
    - CSV Data Storage
    """)

st.divider()

st.success("Use the sidebar to navigate through the application.")
