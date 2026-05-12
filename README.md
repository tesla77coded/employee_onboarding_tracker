# Employee Onboarding Tracker

A simple HR Operations web application built using Streamlit and Python to manage employee onboarding workflows, onboarding status tracking, and HR dashboard analytics.

---

## Features

- Add new employees
- Track onboarding progress
- Manage onboarding checklist tasks
- View onboarding status updates
- HR dashboard analytics
- Department-wise employee distribution
- Employee search and filtering
- Persistent CSV-based data storage

---

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- CSV Storage

---

## Project Structure

```text
employee-onboarding-tracker/
│
├── app.py
├── employees.csv
├── requirements.txt
├── README.md
│
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_Add_Employee.py
│   └── 3_Onboarding_Status.py
│
├── utils/
│   └── helpers.py
│
└── screenshots/
    ├── dashboard.png
    ├── add_employee.png
    └── onboarding_status.png
```

---

## Installation

### Clone Repository

```bash
git clone <your-github-repo-url>
```

### Navigate to Project

```bash
cd employee-onboarding-tracker
```

### Create Virtual Environment

#### Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Dashboard Preview

### HR Dashboard

![Dashboard](screenshots/dashboard.png)

---

### Add Employee Page

![Add Employee](screenshots/add_employee.png)

---

### Onboarding Status Page

![Onboarding Status](screenshots/onboarding_status.png)

---

## Functionalities

### Employee Management

- Add employee records
- Store onboarding information
- Maintain onboarding progress

### Onboarding Workflow

Track:

- Offer letter
- Document submission
- Background verification
- Laptop assignment
- Email creation
- Orientation completion

### Dashboard Analytics

- Total employees
- Pending onboarding
- Completed onboarding
- Department distribution
- Status distribution charts

---

## Future Improvements

- SQLite database integration
- Authentication system
- Employee edit/delete functionality
- Email notification workflow
- Export reports feature

---

## Author

Developed as an HR Operations portfolio project using Python and Streamlit.
