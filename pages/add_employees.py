import streamlit as st
from utils.helpers import save_employee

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
        if not employee_id or not name or not role or not manager:
            st.error("Please fill all required fields.")

        else:
            employee_data = {
                "employee_id": employee_id,
                "name": name,
                "department": department,
                "role": role,
                "joining_date": joining_date,
                "manager": manager,
                "status": "Pending",
                "offer_letter": False,
                "documents_received": False,
                "bgv_completed": False,
                "laptop_assigned": False,
                "email_created": False,
                "orientation_completed": False,
            }

            save_employee(employee_data)

            st.success(f"Employee {name} added successfully!")
