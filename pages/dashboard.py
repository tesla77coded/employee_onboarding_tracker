import streamlit as st
import plotly.express as px
from utils.helpers import load_employees

st.title("HR Dashboard")

df = load_employees()

if df.empty:
    st.warning("No employee records found. Add employees from the Add Employee page.")

else:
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

    st.divider()

    st.subheader("Employee Search & Filters")

    search_name = st.text_input("Search Employee Name")

    status_filter = st.selectbox(
        "Filter by Status", ["All", "Pending", "In Progress", "Completed"]
    )

    filtered_df = df.copy()

    if search_name:
        filtered_df = filtered_df[
            filtered_df["name"].str.contains(search_name, case=False, na=False)
        ]

    if status_filter != "All":
        filtered_df = filtered_df[filtered_df["status"] == status_filter]

    st.subheader("Employee Records")

    st.dataframe(filtered_df)

    st.divider()

    col4, col5 = st.columns(2)

    with col4:
        department_chart = px.pie(
            df, names="department", title="Employees by Department"
        )

        st.plotly_chart(department_chart, use_container_width=True)

    with col5:
        status_chart = px.bar(
            df["status"].value_counts().reset_index(),
            x="status",
            y="count",
            title="Onboarding Status Distribution",
        )

        st.plotly_chart(status_chart, use_container_width=True)
