import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="HRIS Performance Management",
    page_icon="📊",
    layout="wide"
)

# =========================
# LOGIN PAGE
# =========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.markdown("""
    <style>

    /* Remove Streamlit default spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 0rem;
    }

    /* Login background */
    .stApp {
        background: #f5f9fc;
    }

    /* Login title */
    .login-title {
        color: #03045E;
        font-size: 38px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .login-subtitle {
        color: #0077B6;
        font-size: 17px;
        margin-bottom: 30px;
    }

    /* Login button */
    .stButton > button {
        width: 100%;
        background: #0077B6;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px;
        font-size: 16px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background: #0096C7;
        color: white;
    }

    /* Input fields */
.stTextInput > div > div > input {
    border: 1.5px solid #0096C7;
    border-radius: 10px;
    padding: 12px;
    background-color: white;
    color: #03045E;
}

/* Input focus */
.stTextInput > div > div > input:focus {
    border-color: #023E8A;
    box-shadow: 0 0 0 2px rgba(0, 150, 199, 0.15);
}

/* Input labels */
.stTextInput label {
    color: #03045E !important;
    font-weight: 600;
}

    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.2, 1])

    # =========================
    # LEFT SIDE - IMAGE
    # =========================

    with col1:

        st.image(
            "login.jpg",
            use_container_width=True
        )

    # =========================
    # RIGHT SIDE - LOGIN
    # =========================

    with col2:

        st.markdown(
    '<div class="login-title">HRIS Performance</div>',
    unsafe_allow_html=True
)

        st.markdown(
    '<div style="color:#023E8A; font-size:14px; margin-bottom:8px;">'
    'Welcome back'
    '</div>',
    unsafe_allow_html=True
)

        st.markdown(
            '<div class="login-subtitle">'
            'Performance Management System'
            '</div>',
            unsafe_allow_html=True
        )

        username = st.text_input(
    "👤 Username",
            placeholder="Enter your username"
        )

        password = st.text_input(
    "🔒 Password",
            type="password",
            placeholder="Enter your password"
        )

        st.write("")

        if st.button("LOGIN"):

            if username == "admin" and password == "1234":

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error("Invalid username or password")

                st.markdown("</div>", unsafe_allow_html=True)

    st.stop()

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* =========================
   SIDEBAR DESIGN
   ========================= */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #03045E 0%,
        #023E8A 55%,
        #0077B6 100%
    );
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: white;
}

/* Sidebar header */
section[data-testid="stSidebar"] h1 {
    color: white !important;
    font-size: 28px;
    font-weight: 700;
}

/* Sidebar caption */
section[data-testid="stSidebar"] .stCaption {
    color: #CAF0F8 !important;
}

/* Navigation label */
section[data-testid="stSidebar"] label {
    color: white !important;
    font-weight: 600;
}

/* Radio buttons */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

/* Radio option */
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255, 255, 255, 0.08);
    padding: 10px 12px;
    border-radius: 10px;
    transition: 0.2s;
}

/* Hover */
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #0096C7;
}

.stApp {
    background: #F5FAFC;
}

/* Main content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Main text */
.stMarkdown,
.stText,
p,
label {
    color: #white;
}

/* Divider */
hr {
    border-color: #CAF0F8;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #DDD6FE !important;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #EDE9FE !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: #0077B6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-size: 16px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #0096C7;
    color: white;
    transform: translateY(-2px);
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white !important;
    border: 1px solid #C4B5FD !important;
    border-radius: 16px !important;
    padding: 20px !important;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# EMPLOYEE DATA
# =========================================================

employee_ids = [
    f"EMP-{i:03d}" for i in range(1, 26)
]

employee_names = [
    "Ali Ahmad",
    "Siti Aminah",
    "Nur Aisyah",
    "Muhammad Hakim",
    "Sarah Izzati",
    "Amirul Hakim",
    "Nurul Huda",
    "Aiman Zaki",
    "Farah Nabila",
    "Daniel Lim",
    "Hafiz Rahman",
    "Aina Sofea",
    "Izzat Faiz",
    "Nadia Syahirah",
    "Adam Firdaus",
    "Aisyah Rahim",
    "Faris Hakim",
    "Nur Sabrina",
    "Hakim Danish",
    "Sofia Amirah",
    "Rizal Akmal",
    "Nur Farhana",
    "Danish Irfan",
    "Maya Irdina",
    "Arif Haziq"
]

departments = [
    "Information Technology",
    "Human Resources",
    "Finance",
    "Information Technology",
    "Marketing"
] * 5

performance = [
    88, 92, 79, 85, 90,
    82, 87, 91, 78, 86,
    89, 84, 80, 93, 88,
    81, 86, 90, 83, 87,
    85, 92, 79, 88, 84
]

# 20 completed + 5 pending
review_status = (
    ["Completed"] * 20
    + ["Pending"] * 5
)

employee_records = pd.DataFrame({
    "Employee ID": employee_ids,
    "Employee Name": employee_names,
    "Department": departments,
    "Performance": performance,
    "Review Status": review_status
})


# =========================================================
# CALCULATIONS
# =========================================================

total_employees = len(employee_records)

average_performance = employee_records["Performance"].mean()

completed_data = employee_records[
    employee_records["Review Status"] == "Completed"
]

pending_data = employee_records[
    employee_records["Review Status"] == "Pending"
]

completed_reviews = len(completed_data)
pending_reviews = len(pending_data)


# =========================================================
# LOGIN SYSTEM
# =========================================================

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

    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:

        st.subheader("🔐 Administrator Login")

        username = st.text_input("Username")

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


# =========================================================
# SIDEBAR
# =========================================================

# =========================
# SIDEBAR HEADER
# =========================

st.sidebar.markdown(
    "# 🏢 HRIS"
)

st.sidebar.caption(
    "Performance Management"
)

st.sidebar.divider()

st.sidebar.markdown(
    "**📌 NAVIGATION**"
)

pages = [
    "Dashboard",
    "Employee Records",
    "Employee Performance",
    "Performance Review",
    "Reports"
]

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

menu = st.sidebar.radio(
    "",
    pages,
    index=pages.index(
        st.session_state.current_page
    )
)

# =========================
# LOGOUT
# =========================

st.sidebar.divider()

if st.sidebar.button(
    "🚪 Logout",
    key="sidebar_logout",
    use_container_width=True
):
    st.session_state.logged_in = False
    st.session_state.current_page = "Dashboard"
    st.session_state.selected_card = None

    st.rerun()

    st.session_state.logged_in = False
    st.session_state.current_page = "Dashboard"
    st.session_state.selected_card = None

    st.rerun()

st.session_state.current_page = menu

st.sidebar.divider()

st.sidebar.caption("HRIS Performance System")
st.sidebar.caption("© 2026")


# =========================================================
# DASHBOARD
# =========================================================

if menu == "Dashboard":

    st.markdown(
        '<div style="'
        'background: linear-gradient(135deg, #03045E, #0077B6, #0096C7); '
        'padding: 28px; '
        'border-radius: 18px; '
        'margin-bottom: 25px; '
        'box-shadow: 0 8px 20px rgba(3, 4, 94, 0.20);">'

        '<h1 style="'
        'color: white; '
        'margin: 0; '
        'font-size: 36px;">'

        '📊 HRIS Performance Dashboard'

        '</h1>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
    '<h3 style="color:#023E8A;">'
    'Employee Performance Management System'
    '</h3>',
    unsafe_allow_html=True
)

    st.write("")

    st.markdown(
    '<h3 style="color:#03045E;">'
    '👋 Welcome, HR Administrator!'
    '</h3>',
    unsafe_allow_html=True
)

    st.write(
    "Here's an overview of your employee performance records."
)

    st.write("")

    # =====================================================
    # DASHBOARD CARDS
    # =====================================================

    st.markdown("""
    <style>

    div[data-testid="column"] div.stButton > button {
        background: white;
        border: 2px solid #0096C7;
        border-radius: 16px;
        min-height: 145px;
        color: #03045E;
        font-weight: 600;
        box-shadow: 0 6px 18px rgba(3, 4, 94, 0.10);
        transition: all 0.25s ease;
    }

    div[data-testid="column"] div.stButton > button:hover {
        background: #EAF8FC;
        border-color: #0077B6;
        color: #023E8A;
        transform: translateY(-4px);
        box-shadow: 0 10px 25px rgba(0, 119, 182, 0.18);
    }

    </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)

    with col1:

        if st.button(
            f"👥\n\n{total_employees}\n\nTotal Employees",
            key="total_employees",
            use_container_width=True
        ):

            st.session_state["selected_card"] = "employees"

    with col2:

        if st.button(
            f"⭐\n\n{average_performance:.0f}%\n\nAverage Performance",
            key="average_performance",
            use_container_width=True
        ):

            st.session_state["selected_card"] = "performance"

    with col3:

        if st.button(
            f"⏳\n\n{pending_reviews}\n\nPending Reviews",
            key="pending_reviews",
            use_container_width=True
        ):

            st.session_state["selected_card"] = "pending"

    with col4:

        if st.button(
            f"✅\n\n{completed_reviews}\n\nCompleted Reviews",
            key="completed_reviews",
            use_container_width=True
        ):

            st.session_state["selected_card"] = "completed"

                # =========================
    # SELECTED CARD DETAILS
    # =========================

    if st.session_state.get("selected_card") == "employees":

        st.markdown("---")

        st.markdown(
            '<h2 style="color:#03045E;">'
            '👥 Employee List'
            '</h2>',
            unsafe_allow_html=True
        )

        st.write("List of all employees registered in the HRIS.")

        st.dataframe(
            employee_records,
            use_container_width=True,
            hide_index=True
        )

            # =========================
    # DASHBOARD PERFORMANCE SNAPSHOT
    # =========================

    st.markdown("---")

    st.markdown(
        '<h2 style="color:#03045E;">'
        '📊 Performance Snapshot'
        '</h2>',
        unsafe_allow_html=True
    )

    snapshot_col1, snapshot_col2 = st.columns(2)

    with snapshot_col1:

        st.markdown(
            '<div style="'
            'background: linear-gradient(135deg, #03045E, #0077B6); '
            'padding: 22px; '
            'border-radius: 16px; '
            'color: white; '
            'box-shadow: 0 6px 18px rgba(3,4,94,0.15);">'
            
            '<h3 style="color:white;">⭐ Average Performance</h3>'
            
            '<p style="font-size:32px; '
            'font-weight:700; '
            'margin:0;">'
            f'{average_performance:.0f}%'
            '</p>'
            
            '</div>',
            unsafe_allow_html=True
        )

    with snapshot_col2:

        top_employee = employee_records.loc[
            employee_records["Performance"].idxmax()
        ]

        st.markdown(
            '<div style="'
            'background: linear-gradient(135deg, #023E8A, #0096C7); '
            'padding: 22px; '
            'border-radius: 16px; '
            'color: white; '
            'box-shadow: 0 6px 18px rgba(3,4,94,0.15);">'
            
            '<h3 style="color:white;">🏆 Top Performer</h3>'
            
            '<p style="font-size:26px; '
            'font-weight:700; '
            'margin:0;">'
            f'{top_employee["Employee ID"]}'
            '</p>'
            
            f'<p style="margin:5px 0 0 0;">'
            f'Performance: {top_employee["Performance"]}%'
            '</p>'
            
            '</div>',
            unsafe_allow_html=True
        )

            # =========================
    # PERFORMANCE OVERVIEW
    # =========================

    if st.session_state.get("selected_card") == "performance":

        st.markdown("---")

        st.markdown(
            '<h2 style="color:#03045E;">'
            '⭐ Performance Overview'
            '</h2>',
            unsafe_allow_html=True
        )

        st.write(
            "Overview of employee performance based on performance scores."
        )

        performance_col1, performance_col2 = st.columns(2)

        with performance_col1:

            st.metric(
                "Average Performance",
                f"{average_performance:.0f}%"
            )

        with performance_col2:

            highest_performance = employee_records["Performance"].max()

            st.metric(
                "Highest Performance",
                f"{highest_performance}%"
            )

        st.markdown("### 📊 Employee Performance")

        fig = px.bar(
            employee_records,
            x="Employee ID",
            y="Performance",
            title="Employee Performance Overview"
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="#03045E")
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        


    # =====================================================
    # CARD DETAILS
    # =====================================================

    if "selected_card" not in st.session_state:

        st.session_state["selected_card"] = None


    # -----------------------------------------------------
    # TOTAL EMPLOYEES
    # -----------------------------------------------------

    if st.session_state["selected_card"] == "employees":

        st.divider()

        st.subheader(
            "👥 All Employee Records"
        )

        st.info(
            f"Total Employees: {total_employees}"
        )

        st.dataframe(
            employee_records[
                [
                    "Employee ID",
                    "Employee Name",
                    "Department",
                    "Performance",
                    "Review Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


    # -----------------------------------------------------
    # AVERAGE PERFORMANCE
    # -----------------------------------------------------

    elif st.session_state["selected_card"] == "performance":

        st.divider()

        st.subheader(
            "⭐ Employee Performance Overview"
        )

        st.info(
            f"Average Performance: "
            f"{average_performance:.1f}%"
        )

        performance_data = employee_records[
            [
                "Employee ID",
                "Employee Name",
                "Department",
                "Performance"
            ]
        ].sort_values(
            by="Performance",
            ascending=False
        )

        st.dataframe(
            performance_data,
            use_container_width=True,
            hide_index=True
        )


      # =========================
    # PENDING REVIEWS
    # =========================

    if st.session_state.get("selected_card") == "pending":

        st.markdown("---")

        st.markdown(
            '<h2 style="color:#03045E;">'
            '⏳ Pending Reviews'
            '</h2>',
            unsafe_allow_html=True
        )

        st.write(
            "Employees whose performance reviews are still pending."
        )

        pending_df = employee_records[
            employee_records["Review Status"] == "Pending"
        ]

        st.metric(
            "Pending Reviews",
            len(pending_df)
        )

        if len(pending_df) > 0:

            st.dataframe(
                pending_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "🎉 All employee performance reviews have been completed!"
            )


     # =========================
    # COMPLETED REVIEWS
    # =========================

    if st.session_state.get("selected_card") == "completed":

        st.markdown("---")

        st.markdown(
            '<h2 style="color:#03045E;">'
            '✅ Completed Reviews'
            '</h2>',
            unsafe_allow_html=True
        )

        st.write(
            "Employees whose performance reviews have been completed."
        )

        completed_df = employee_records[
            employee_records["Review Status"] == "Completed"
        ]

        st.metric(
            "Completed Reviews",
            len(completed_df)
        )

        if len(completed_df) > 0:

            st.dataframe(
                completed_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No completed performance reviews found."
            )


# =========================================================
# EMPLOYEE RECORDS
# =========================================================

elif menu == "Employee Records":

    st.markdown(
        '<div style="'
        'background: linear-gradient(135deg, #03045E, #0077B6, #0096C7); '
        'padding: 25px; '
        'border-radius: 18px; '
        'margin-bottom: 25px; '
        'box-shadow: 0 8px 20px rgba(3, 4, 94, 0.20);">'

        '<h1 style="'
        'color: white; '
        'margin: 0; '
        'font-size: 34px;">'

        '👥 Employee Records'

        '</h1>'

        '<p style="'
        'color: #CAF0F8; '
        'margin: 6px 0 0 0; '
        'font-size: 15px;">'

        'Employee Information Management'

        '</p>'

        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<h3 style="color:#023E8A;">'
        '📋 Employee List'
        '</h3>',
        unsafe_allow_html=True
    )

    st.info(
        f"👥 Total Employees: {total_employees}"
    )

    st.dataframe(
        employee_records,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# EMPLOYEE PERFORMANCE
# =========================================================

elif menu == "Employee Performance":

    st.markdown(
        '<div style="'
        'background: linear-gradient(135deg, #03045E, #0077B6, #0096C7); '
        'padding: 25px; '
        'border-radius: 18px; '
        'margin-bottom: 25px; '
        'box-shadow: 0 8px 20px rgba(3, 4, 94, 0.20);">'

        '<h1 style="'
        'color: white; '
        'margin: 0; '
        'font-size: 34px;">'

        '⭐ Employee Performance'

        '</h1>'

        '<p style="'
        'color: #CAF0F8; '
        'margin: 6px 0 0 0; '
        'font-size: 15px;">'

        'Employee Performance Analysis & Comparison'

        '</p>'

        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<h3 style="color:#023E8A;">'
        '📊 Performance Overview'
        '</h3>',
        unsafe_allow_html=True
    )

    st.write(
        "View employee performance records, comparison and top performer."
    )

    st.write("")

    # =========================
    # PERFORMANCE SUMMARY
    # =========================

    performance_col1, performance_col2 = st.columns(2)

    with performance_col1:

        st.metric(
            "⭐ Average Performance",
            f"{average_performance:.0f}%"
        )

    with performance_col2:

        top_employee = employee_records.loc[
            employee_records["Performance"].idxmax()
        ]

        st.metric(
            "🏆 Top Performer",
            top_employee["Employee ID"]
        )

    st.write("")

    # =========================
    # PERFORMANCE CHART
    # =========================

    st.markdown(
        '<h3 style="color:#023E8A;">'
        '📊 Employee Performance Comparison'
        '</h3>',
        unsafe_allow_html=True
    )

    fig_performance = px.bar(
    employee_records,
    x="Employee ID",
    y="Performance",
    title="Employee Performance Score",
    color="Performance",
    color_continuous_scale=[
        "#03045E",
        "#023E8A",
        "#0077B6",
        "#0096C7"
    ]
)

    fig_performance.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(
        color="#03045E"
    ),
    coloraxis_colorbar=dict(
        title="Performance"
    )
)

    st.plotly_chart(
        fig_performance,
        use_container_width=True
    )

    # =========================
    # PERFORMANCE TABLE
    # =========================

    st.markdown(
        '<h3 style="color:#023E8A;">'
        '📋 Performance Records'
        '</h3>',
        unsafe_allow_html=True
    )

    st.dataframe(
        employee_records,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # TOP PERFORMER
    # =====================================================

    st.subheader(
        "🏆 Top Performer"
    )

    top_employee = employee_records.loc[
        employee_records["Performance"].idxmax()
    ]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Employee",
            top_employee["Employee Name"]
        )

    with col2:

        st.metric(
            "Performance Score",
            f"{top_employee['Performance']}%"
        )

    with col3:

        st.metric(
            "Department",
            top_employee["Department"]
        )


# =========================================================
# PERFORMANCE REVIEW
# =========================================================

elif menu == "Performance Review":

    st.markdown(
        '<div style="'
        'background: linear-gradient(135deg, #03045E, #0077B6, #0096C7); '
        'padding: 25px; '
        'border-radius: 18px; '
        'margin-bottom: 25px; '
        'box-shadow: 0 8px 20px rgba(3, 4, 94, 0.20);">'

        '<h1 style="'
        'color: white; '
        'margin: 0; '
        'font-size: 34px;">'

        '📝 Employee Performance Review'

        '</h1>'

        '<p style="'
        'color: #CAF0F8; '
        'margin: 6px 0 0 0; '
        'font-size: 15px;">'

        'Employee Performance Evaluation'

        '</p>'

        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div style="'
        'background: #EAF8FC; '
        'padding: 20px; '
        'border-radius: 14px; '
        'border-left: 5px solid #0096C7; '
        'margin-bottom: 25px;">'

        '<h3 style="'
        'color: #03045E; '
        'margin: 0 0 8px 0;">'

        '👋 Welcome, Manager!'

        '</h3>'

        '<p style="'
        'color: #023E8A; '
        'margin: 0; '
        'line-height: 1.6;">'

        "You're about to complete an employee performance review. "
        "Please evaluate the employee's performance based on the criteria "
        "below and provide constructive feedback to support their development."

        '</p>'

        '</div>',
        unsafe_allow_html=True
    )


    st.markdown(
    '<h3 style="color:#023E8A;">'
    '👤 Employee Information'
    '</h3>',
    unsafe_allow_html=True
)

    col1, col2 = st.columns(2)

    with col1:

        employee = st.selectbox(
            "Employee Name",
            employee_names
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

    review_date = st.date_input(
        "Review Date"
    )

    st.divider()


    # =====================================================
    # PERFORMANCE CRITERIA
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '📊 Performance Criteria'
    '</h3>',
    unsafe_allow_html=True
)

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


    # =====================================================
    # COMMENTS
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '💬 Manager Comments'
    '</h3>',
    unsafe_allow_html=True
)

    comments = st.text_area(
        "Enter performance comments",
        placeholder="Write comments or feedback about the employee..."
    )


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

        st.markdown(
    '<h3 style="color:#023E8A;">'
    '📋 Review Summary'
    '</h3>',
    unsafe_allow_html=True
)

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


# =========================================================
# REPORTS
# =========================================================

elif menu == "Reports":

    st.markdown(
        '<div style="'
        'background: linear-gradient(135deg, #03045E, #0077B6, #0096C7); '
        'padding: 25px; '
        'border-radius: 18px; '
        'margin-bottom: 25px; '
        'box-shadow: 0 8px 20px rgba(3, 4, 94, 0.20);">'

        '<h1 style="'
        'color: white; '
        'margin: 0; '
        'font-size: 34px;">'

        '📈 Performance Reports'

        '</h1>'

        '<p style="'
        'color: #CAF0F8; '
        'margin: 6px 0 0 0; '
        'font-size: 15px;">'

        'Employee Performance Analysis & Reporting'

        '</p>'

        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "View employee performance analysis and generate reports."
    )


    # =====================================================
    # PERFORMANCE SUMMARY
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '📊 Performance Summary'
    '</h3>',
    unsafe_allow_html=True
)

    highest_score = employee_records[
        "Performance"
    ].max()

    lowest_score = employee_records[
        "Performance"
    ].min()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Average Performance",
            f"{average_performance:.1f}%"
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


    # =====================================================
    # PERFORMANCE RANKING
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '🏆 Employee Performance Ranking'
    '</h3>',
    unsafe_allow_html=True
)

    report_df = employee_records[
        [
            "Employee ID",
            "Employee Name",
            "Department",
            "Performance",
            "Review Status"
        ]
    ].sort_values(
        by="Performance",
        ascending=False
    ).reset_index(drop=True)

    report_df.insert(
        0,
        "Rank",
        range(1, len(report_df) + 1)
    )

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )


    st.divider()


    # =====================================================
    # CHART
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '📊 Performance Comparison'
    '</h3>',
    unsafe_allow_html=True
)

    chart = px.bar(
    report_df,
    x="Employee Name",
    y="Performance",
    title="Employee Performance Score",
    text="Performance",
    color="Performance",
    color_continuous_scale=[
        "#03045E",
        "#023E8A",
        "#0077B6",
        "#0096C7"
    ]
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


    st.divider()


    # =====================================================
    # DOWNLOAD REPORT
    # =====================================================

    st.markdown(
    '<h3 style="color:#023E8A;">'
    '📥 Download Report'
    '</h3>',
    unsafe_allow_html=True
)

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