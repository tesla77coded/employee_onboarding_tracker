import pandas as pd
import os

CSV_FILE = "employees.csv"


def load_employees():

    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)

    return pd.DataFrame(
        columns=[
            "employee_id",
            "name",
            "department",
            "role",
            "joining_date",
            "manager",
            "status",
            "offer_letter",
            "documents_received",
            "bgv_completed",
            "laptop_assigned",
            "email_created",
            "orientation_completed",
        ]
    )


def save_employee(employee_data):
    df = load_employees()

    new_employee = pd.DataFrame([employee_data])
    df = pd.concat([df, new_employee], ignore_index=True)

    df.to_csv(CSV_FILE, index=False)
