import streamlit as st
from utils.helpers import load_employees, update_employee

st.title("Onboarding Status")

df = load_employees()

if df.empty:
    st.warning("No employees found.")

else:
    employee_options = (df["employee_id"] + " - " + df["name"]).tolist()

    selected_employee = st.selectbox("Select Employee", employee_options)

    employee_id = selected_employee.split(" - ")[0]

    employee_data = df[df["employee_id"] == employee_id].iloc[0]

    st.subheader("Onboarding Checklist")

    offer_letter = st.checkbox("Offer Letter Sent", value=employee_data["offer_letter"])

    documents_received = st.checkbox(
        "Documents Received", value=employee_data["documents_received"]
    )

    bgv_completed = st.checkbox(
        "Background Verification Completed", value=employee_data["bgv_completed"]
    )

    laptop_assigned = st.checkbox(
        "Laptop Assigned", value=employee_data["laptop_assigned"]
    )

    email_created = st.checkbox("Email Created", value=employee_data["email_created"])

    orientation_completed = st.checkbox(
        "Orientation Completed", value=employee_data["orientation_completed"]
    )

    if (
        offer_letter
        and documents_received
        and bgv_completed
        and laptop_assigned
        and email_created
        and orientation_completed
    ):
        status = "Completed"

    else:
        status = "In Progress"

    st.write(f"Current Status: {status}")

    if st.button("Update Onboarding Status"):
        updated_data = {
            "offer_letter": offer_letter,
            "documents_received": documents_received,
            "bgv_completed": bgv_completed,
            "laptop_assigned": laptop_assigned,
            "email_created": email_created,
            "orientation_completed": orientation_completed,
            "status": status,
        }

        update_employee(employee_id, updated_data)

        st.success("Onboarding status updated successfully!")
