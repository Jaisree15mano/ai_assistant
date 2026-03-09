import streamlit as st
import pandas as pd
import os
from modules.auth import login_user, register_teacher
from modules.dashboard import dashboard
from modules.student_dashboard import student_dashboard

# File paths
TEACHER_FILE = "data/teachers.csv"
STUDENT_FILE = "data/students.csv"

# Initialize CSV files if not exist
for file, cols in [
    (TEACHER_FILE, ["name","email","phone","subject","password"]),
    (STUDENT_FILE, ["name","reg_no","department","marks","attendance","phone"])
]:
    if not os.path.exists(file):
        pd.DataFrame(columns=cols).to_csv(file,index=False)

# ---------------- SESSION STATE ---------------- #
if "page" not in st.session_state:
    st.session_state.page = "home"

if "teacher_email" not in st.session_state:
    st.session_state.teacher_email = ""

if "teacher_name" not in st.session_state:
    st.session_state.teacher_name = ""

if "student_reg" not in st.session_state:
    st.session_state.student_reg = ""

if st.session_state.page == "teacher_dashboard":
    dashboard()
    st.stop()

elif st.session_state.page == "student_dashboard":
    student_dashboard()
    st.stop()

# ---------------- HOME PAGE ---------------- #
st.title("🖥️ AI Powered Teaching Assistant")

role = st.selectbox("Login as", ["Select Role","Teacher","Student"])

# ---------------- TEACHER ---------------- #
if role=="Teacher":

    page_option = st.selectbox("Action", ["Select Action","Login","Register"])

    if page_option=="Login":

        st.subheader("Teacher Login")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            user = login_user(email,password,role="teacher")

            if user:

                st.success("Login Successful")

                st.session_state.teacher_email = user["email"]
                st.session_state.teacher_name = user["name"]
                st.session_state.page = "teacher_dashboard"

                st.rerun()

            else:
                st.error("Invalid Login Credentials")

    elif page_option=="Register":

        st.subheader("Teacher Register")

        name = st.text_input("Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        subject = st.text_input("Subject Handling")
        password = st.text_input("Password", type="password")

        if st.button("Register"):

            register_teacher(name,email,phone,subject,password)

            st.success("Teacher Registered Successfully! You can login now.")


# ---------------- STUDENT ---------------- #
elif role=="Student":

    st.subheader("Student Login")

    reg_no = st.text_input("Registration Number")
    password = st.text_input("Password (last 4 digits of Reg No)", type="password")

    if st.button("Login as Student"):

        user = login_user(reg_no,password,role="student")

        if user:

            st.success("Login Successful")

            st.session_state.student_reg = reg_no
            st.session_state.page = "student_dashboard"

            st.rerun()

        else:
            st.error("Invalid Login Credentials")


# ---------------- DASHBOARD REDIRECTION ---------------- #

if st.session_state.page == "teacher_dashboard":
    dashboard()

elif st.session_state.page == "student_dashboard":
    student_dashboard()