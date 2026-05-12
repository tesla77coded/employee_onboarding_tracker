import streamlit as st

st.title("Add Employee")

with st.form("employee form"):
    employee_id = st.text_input("Employee ID")
    name = st.text_input("Employee Name")

    department = st.selectbox(
        "Department", ["HR", "Engineering", "Sales", "Marketing", "Finance"]
    )

    role = st.text_input("Role")
    joining_date = st.date_input("Joining Date")
    manager = st.text_input("Manager Name")

    submitted = st.form_submit_button("Add Employee")

    if submitted:
        st.success(f"Employee {name} added successfully!")
