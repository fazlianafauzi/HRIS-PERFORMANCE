import streamlit as st

st.set_page_config(
    page_title="HRIS Performance Management",
    page_icon="📊",
    layout="wide"
)

import pandas as pd
import plotly.express as px

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f8f9ff;
}

/* Main title */
h1 {
    color: #4338ca;
    font-weight: 700;
}

h2 {
    color: #4f46e5;
    font-weight: 700;
}

h3 {
    color: #6366f1;
    font-weight: 600;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #eef2ff;
    padding-top: 20px;
}

[data-testid="stSidebar"] h1 {
    color: #4338ca;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #ffffff,
        #eef2ff
    );

    border: 1px solid #c7d2fe;
    padding: 18px;
    border-radius: 14px;

    box-shadow: 0px 4px 12px rgba(79, 70, 229, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #4b5563;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #4338ca;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #4f46e5,
        #7c3aed
    );

    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #4338ca,
        #6d28d9
    );

    color: white;
}

/* Select boxes and input boxes */
.stSelectbox > div > div,
.stTextInput > div > div,
.stNumberInput > div > div {
    border-radius: 10px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #c7d2fe;
}

/* Success message */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# LOGIN SYSTEM
# =========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def login_page():

    st.markdown(
        "<h1 style='text-align: center;'>🏢 HRIS</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align: center;'>"
        "Performance Management System"
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("🔐 Administrator Login")

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            if username == "admin" and password == "1234":

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )


if not st.session_state.logged_in:

    login_page()
    st.stop()

# =========================
# SIDEBAR
# =========================

st.sidebar.markdown(
    """
    <div style="
        text-align: center;
        padding: 10px 0 20px 0;
    ">
        <div style="font-size: 42px;">🏢</div>
        <h2 style="
            color: #4338ca;
            margin: 5px 0 0 0;
        ">
            HRIS
        </h2>
        <p style="
            color: #6b7280;
            font-size: 13px;
            margin-top: 2px;
        ">
            Performance Management
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.markdown(
    "**📌 NAVIGATION**"
)

menu = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Employee Performance",
        "Performance Review",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="
        background-color: #f5f3ff;
        padding: 12px;
        border-radius: 10px;
        margin-bottom: 10px;
    ">
        <div style="font-size: 14px; font-weight: bold; color: #4338ca;">
            👤 HR Administrator
        </div>
        <div style="font-size: 12px; color: #6b7280; margin-top: 3px;">
            System Administrator
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if st.sidebar.button(
    "🚪 Logout",
    use_container_width=True
):
    st.session_state.logged_in = False
    st.rerun()

st.sidebar.divider()

st.sidebar.caption("HRIS Performance System")
st.sidebar.caption("© 2026")

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

# =========================
# DASHBOARD HEADER
# =========================

    st.markdown(
    '<div style="background: linear-gradient(135deg, #4f46e5, #7c3aed); '
    'padding: 28px; border-radius: 18px; margin-bottom: 25px;">'
    '<h1 style="color: white; margin: 0; font-size: 36px;">'
    '📊 HRIS Performance Dashboard'
    '</h1>'
    '</div>',
    unsafe_allow_html=True
)

    st.markdown(
    "### Employee Performance Management System"
)

    st.write("")

# =========================
# WELCOME MESSAGE
# =========================

    st.markdown(
    """
    <div style="background-color: white; padding: 20px; border-radius: 12px;">
        <h3 style="color: #4338ca;">👋 Welcome, HR Administrator!</h3>
        <p style="color: #6b7280;">Here's an overview of your employee performance records.</p>
    </div>
    """,
    unsafe_allow_html=True
)

    # =========================
    # PERFORMANCE DATA
    # =========================

    performance_data = {
        "Employee": [
            "Ali Ahmad",
            "Siti Aminah",
            "Nur Aisyah",
            "Muhammad Hakim",
            "Sarah Izzati"
        ],

        "Department": [
            "IT",
            "HR",
            "Finance",
            "IT",
            "Marketing"
        ],

        "Performance": [
            88,
            92,
            79,
            85,
            90
        ]
    }

    df = pd.DataFrame(performance_data)

    # =========================
    # METRIC CARDS
    # =========================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #dbeafe, #eff6ff);
                padding: 20px;
                border-radius: 15px;
                border-left: 5px solid #3b82f6;
                box-shadow: 0px 4px 10px rgba(59,130,246,0.10);
            ">
                <h3 style="margin:0;">👥</h3>
                <h2 style="margin:5px 0; color:#2563eb;">25</h2>
                <p style="margin:0; color:#475569;">
                    Total Employees
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #ede9fe, #f5f3ff);
                padding: 20px;
                border-radius: 15px;
                border-left: 5px solid #8b5cf6;
                box-shadow: 0px 4px 10px rgba(139,92,246,0.10);
            ">
                <h3 style="margin:0;">⭐</h3>
                <h2 style="margin:5px 0; color:#7c3aed;">85%</h2>
                <p style="margin:0; color:#475569;">
                    Average Performance
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #fef3c7, #fffbeb);
                padding: 20px;
                border-radius: 15px;
                border-left: 5px solid #f59e0b;
                box-shadow: 0px 4px 10px rgba(245,158,11,0.10);
            ">
                <h3 style="margin:0;">⏳</h3>
                <h2 style="margin:5px 0; color:#d97706;">5</h2>
                <p style="margin:0; color:#475569;">
                    Pending Reviews
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #dcfce7, #f0fdf4);
                padding: 20px;
                border-radius: 15px;
                border-left: 5px solid #22c55e;
                box-shadow: 0px 4px 10px rgba(34,197,94,0.10);
            ">
                <h3 style="margin:0;">✅</h3>
                <h2 style="margin:5px 0; color:#16a34a;">20</h2>
                <p style="margin:0; color:#475569;">
                    Completed Reviews
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # =========================
    # PERFORMANCE OVERVIEW
    # =========================

    st.markdown(
    """
    <div style="background-color: white; padding: 20px; border-radius: 12px; border: 1px solid #e5e7eb; margin-top: 15px;">
        <h2 style="color: #4338ca;">📈 Performance Overview</h2>
        <p style="color: #6b7280;">Overview of employee performance scores across departments.</p>
    </div>
    """,
    unsafe_allow_html=True
)

    st.write("")

    # =========================
    # TABLE + CHART
    # =========================

    col1, col2 = st.columns([1, 1.3])

    with col1:

        st.markdown("### 👥 Employee Performance Records")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.markdown("### 📊 Employee Performance Comparison")

        chart = px.bar(
            df,
            x="Employee",
            y="Performance",
            title="Employee Performance Score",
            text="Performance"
        )

        chart.update_traces(
            texttemplate="%{text}%",
            textposition="outside"
        )

        chart.update_layout(
            yaxis_title="Performance (%)",
            xaxis_title="Employee",
            yaxis=dict(range=[0, 100])
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

    # =========================
    # TOP PERFORMER
    # =========================

    top_employee = df.loc[df["Performance"].idxmax()]

    st.subheader("🏆 Top Performer")

    st.write("Employee:", top_employee["Employee"])
    st.write("Performance Score:", top_employee["Performance"], "%")


# =========================
# EMPLOYEE PERFORMANCE
# =========================

elif menu == "Employee Performance":

    st.title("👥 Employee Performance")

    st.write(
        "View employee information and performance records."
    )

    st.divider()

    # Employee Selection
    st.subheader("🔎 Employee Search")

    employee = st.selectbox(
        "Select Employee",
        [
            "Ali Ahmad",
            "Siti Aminah",
            "Nur Aisyah",
            "Muhammad Hakim",
            "Sarah Izzati"
        ]
    )

    # Employee Information
    st.subheader("👤 Employee Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**Employee Name**")
        st.write(employee)

    with col2:
        st.write("**Employee ID**")
        st.write("EMP-2026-001")

    with col3:
        st.write("**Department**")
        st.write("Information Technology")

    st.divider()

    # Performance Score
    st.subheader("⭐ Performance Overview")

    score = {
        "Ali Ahmad": 88,
        "Siti Aminah": 92,
        "Nur Aisyah": 79,
        "Muhammad Hakim": 85,
        "Sarah Izzati": 90
    }

    performance_score = score[employee]

    if performance_score >= 90:
        status = "Excellent"
    elif performance_score >= 80:
        status = "Good"
    elif performance_score >= 70:
        status = "Needs Improvement"
    else:
        status = "Poor"

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Performance Score",
            f"{performance_score}%"
        )

    with col2:
        st.metric(
            "Performance Status",
            status
        )

    with col3:
        st.metric(
            "Review Year",
            "2026"
        )

    st.progress(
        performance_score / 100
    )

    st.divider()

    # Performance History
    st.subheader("📈 Performance History")

    history_data = {
        "Year": [
            "2023",
            "2024",
            "2025",
            "2026"
        ],
        "Performance": [
            performance_score - 8,
            performance_score - 5,
            performance_score - 2,
            performance_score
        ]
    }

    history_df = pd.DataFrame(history_data)

    st.line_chart(
        history_df.set_index("Year")
    )

    st.divider()

    # Performance Remarks
    st.subheader("💬 Performance Remarks")

    if status == "Excellent":
        st.success(
            "Employee demonstrates excellent overall performance."
        )

    elif status == "Good":
        st.info(
            "Employee demonstrates good overall performance "
            "with opportunities for further improvement."
        )

    elif status == "Needs Improvement":
        st.warning(
            "Employee performance requires improvement."
        )

    else:
        st.error(
            "Employee performance requires immediate attention."
        )


# =========================
# PERFORMANCE REVIEW
# =========================

elif menu == "Performance Review":

    st.title("📝 Employee Performance Review")

    st.write(
        "Complete the performance evaluation for the selected employee."
    )

    st.divider()

    # Employee Information
    st.subheader("👤 Employee Information")

    col1, col2 = st.columns(2)

    with col1:
        employee = st.selectbox(
            "Employee Name",
            [
                "Ali Ahmad",
                "Siti Aminah",
                "Nur Aisyah",
                "Muhammad Hakim",
                "Sarah Izzati"
            ]
        )

    with col2:
        department = st.selectbox(
            "Department",
            [
                "Information Technology",
                "Human Resources",
                "Finance",
                "Marketing"
            ]
        )

    review_date = st.date_input("Review Date")

    st.divider()

    # Performance Criteria
    st.subheader("📊 Performance Criteria")

    col1, col2 = st.columns(2)

    with col1:

        attendance = st.slider(
            "Attendance",
            1,
            5,
            3
        )

        communication = st.slider(
            "Communication Skills",
            1,
            5,
            3
        )

        teamwork = st.slider(
            "Teamwork",
            1,
            5,
            3
        )

    with col2:

        productivity = st.slider(
            "Productivity",
            1,
            5,
            3
        )

        responsibility = st.slider(
            "Responsibility",
            1,
            5,
            3
        )

        problem_solving = st.slider(
            "Problem Solving",
            1,
            5,
            3
        )

    st.divider()

    # Comments
    st.subheader("💬 Manager Comments")

    comments = st.text_area(
        "Enter performance comments",
        placeholder="Write comments or feedback about the employee..."
    )

    # Submit
    if st.button(
        "✅ Submit Performance Review",
        use_container_width=True
    ):

        average = (
            attendance
            + communication
            + teamwork
            + productivity
            + responsibility
            + problem_solving
        ) / 6

        if average >= 4:
            status = "Excellent"
        elif average >= 3:
            status = "Good"
        elif average >= 2:
            status = "Needs Improvement"
        else:
            status = "Poor"

        st.success(
            f"Performance review for {employee} submitted successfully!"
        )

        st.divider()

        st.subheader("📋 Review Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Average Score",
                f"{average:.2f} / 5"
            )

        with col2:
            st.metric(
                "Performance",
                status
            )

        with col3:
            st.metric(
                "Department",
                department
            )

        st.write(
            f"**Review Date:** {review_date}"
        )

        st.write(
            f"**Manager Comments:** {comments}"
        )


# =========================
# REPORTS
# =========================

elif menu == "Reports":

    st.title("📈 Performance Reports")

    st.write(
        "View employee performance analysis and generate reports."
    )

    st.divider()

    # Employee Performance Data
    report_data = {
        "Employee": [
            "Ali Ahmad",
            "Siti Aminah",
            "Nur Aisyah",
            "Muhammad Hakim",
            "Sarah Izzati"
        ],
        "Department": [
            "Information Technology",
            "Human Resources",
            "Finance",
            "Information Technology",
            "Marketing"
        ],
        "Performance Score": [
            88,
            92,
            79,
            85,
            90
        ]
    }

    report_df = pd.DataFrame(report_data)

    # Ranking
    report_df = report_df.sort_values(
        by="Performance Score",
        ascending=False
    )

    report_df.insert(
        0,
        "Rank",
        range(1, len(report_df) + 1)
    )

    # Summary
    st.subheader("📊 Performance Summary")

    average_score = report_df["Performance Score"].mean()
    highest_score = report_df["Performance Score"].max()
    lowest_score = report_df["Performance Score"].min()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Performance",
            f"{average_score:.1f}%"
        )

    with col2:
        st.metric(
            "Highest Score",
            f"{highest_score}%"
        )

    with col3:
        st.metric(
            "Lowest Score",
            f"{lowest_score}%"
        )

    st.divider()

    # Ranking Table
    st.subheader("🏆 Employee Performance Ranking")

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Chart
    st.subheader("📊 Performance Comparison")

    chart = px.bar(
        report_df,
        x="Employee",
        y="Performance Score",
        title="Employee Performance Score"
    )

    st.plotly_chart(
        chart,
        use_container_width=True
    )

    st.divider()

    # Download Report
    st.subheader("📥 Download Report")

    csv_data = report_df.to_csv(
        index=False
    )

    st.download_button(
        label="Download Performance Report (CSV)",
        data=csv_data,
        file_name="employee_performance_report.csv",
        mime="text/csv",
        use_container_width=True
    )