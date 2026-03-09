import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from modules.ai_prediction import predict_result
from modules.ai_chatbot import teacher_ai_answer

STUDENT_FILE = "data/students.csv"
FEEDBACK_FILE = "data/feedback.csv"
SCHEDULE_FILE = "data/schedule.csv"


def dashboard():

    st.title("👩‍🏫 Teacher Dashboard")

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Profile",
            "Add Student",
            "Student Details",
            "Student Analysis",
            "Feedback Analysis",
            "Schedule Management",
            "AI Assistant"
        ]
    )

    # ---------------- PROFILE ----------------

    if menu == "Profile":

        st.subheader("Teacher Profile")

        teacher_df = pd.read_csv("data/teachers.csv")

        teacher = teacher_df[teacher_df["email"] == st.session_state.teacher_email]

        if not teacher.empty:

            teacher = teacher.iloc[0]

            st.write("Name:", teacher["name"])
            st.write("Email:", teacher["email"])
            st.write("Phone:", teacher["phone"])
            st.write("Subject Handling:", teacher["subject"])

       


    # ---------------- ADD STUDENT ----------------

    elif menu == "Add Student":

        st.subheader("Add Student")

        name = st.text_input("Student Name")
        reg_no = st.text_input("Register Number")
        dept = st.selectbox("Department",["CSE","ECE","MECH"])
        marks = st.number_input("Marks",0,100)
        attendance = st.number_input("Attendance",0,100)

        if st.button("Add Student"):

            if not os.path.exists(STUDENT_FILE):
                df = pd.DataFrame(columns=["name","reg_no","department","marks","attendance"])
            else:
                df = pd.read_csv(STUDENT_FILE)

            new = pd.DataFrame([{
                "name":name,
                "reg_no":reg_no,
                "department":dept,
                "marks":marks,
                "attendance":attendance
            }])

            df = pd.concat([df,new],ignore_index=True)

            df.to_csv(STUDENT_FILE,index=False)

            st.success("Student Added Successfully")


    # ---------------- STUDENT DETAILS ----------------

    elif menu == "Student Details":

        st.subheader("Student Details")

        if not os.path.exists(STUDENT_FILE):
            st.warning("No students available")
            return

        students = pd.read_csv(STUDENT_FILE)

        st.dataframe(students)

        st.write("### Update / Delete Student")

        student_list = students["reg_no"].tolist()

        selected = st.selectbox("Select Student",student_list)

        student_row = students[students["reg_no"]==selected]

        name = st.text_input("Name",student_row["name"].values[0])

        dept = st.selectbox(
            "Department",
            ["CSE","ECE","MECH"],
            index=["CSE","ECE","MECH"].index(student_row["department"].values[0])
        )

        marks = st.number_input(
            "Marks",
            value=int(student_row["marks"].values[0])
        )

        attendance = st.number_input(
            "Attendance",
            value=int(student_row["attendance"].values[0])
        )

        col1,col2 = st.columns(2)

        if col1.button("Update Student"):

            students.loc[
                students["reg_no"]==selected,
                ["name","department","marks","attendance"]
            ] = [name,dept,marks,attendance]

            students.to_csv(STUDENT_FILE,index=False)

            st.success("Student Updated")


        if col2.button("Delete Student"):

            students = students[students["reg_no"]!=selected]

            students.to_csv(STUDENT_FILE,index=False)

            st.success("Student Deleted")


    # ---------------- STUDENT ANALYSIS ----------------

    elif menu == "Student Analysis":

        st.subheader("Student Performance Analysis")

        if not os.path.exists(STUDENT_FILE):
            st.warning("No student data available")
            return

        students = pd.read_csv(STUDENT_FILE)

        if students.empty:
            st.warning("No student records")
            return
        
        def highlight_low_marks(row):
            if row["marks"] < 40:
                return ['background-color: #ffcccc'] * len(row)
            return [''] * len(row)

        styled_df = students.style.apply(highlight_low_marks, axis=1)

        st.dataframe(styled_df)

        

        st.write("### Marks Distribution")

        plt.figure()
        plt.hist(students["marks"],bins=10)
        st.pyplot(plt)

        st.write("### Weak Students")

        students["marks"] = pd.to_numeric(students["marks"], errors="coerce")
        students["attendance"] = pd.to_numeric(students["attendance"], errors="coerce")

        weak = students[students["marks"] < 40]

        if not weak.empty:

            st.error("Weak Students Found")

            st.dataframe(weak)

        else:
            st.success("No Weak Students")


        st.write("### AI Performance Prediction")

        student = st.selectbox("Select Student",students["name"])

        row = students[students["name"]==student]

        marks = int(row["marks"].values[0])
        attendance = int(row["attendance"].values[0])

        result = predict_result(marks,attendance)

        st.info("AI Prediction: " + result)


    # ---------------- FEEDBACK ANALYSIS ----------------

    elif menu == "Feedback Analysis":

        st.subheader("Feedback Sentiment Analysis")

        if not os.path.exists(FEEDBACK_FILE):
            st.warning("No feedback available")
            return

        feedback = pd.read_csv(FEEDBACK_FILE)

        if feedback.empty:
            st.warning("No feedback data")
            return

        st.dataframe(feedback)

        st.write("### Sentiment Distribution")

        counts = feedback["sentiment"].value_counts()

        plt.figure()
        plt.pie(counts,labels=counts.index,autopct="%1.1f%%")
        st.pyplot(plt)


    # ---------------- SCHEDULE MANAGEMENT ----------------

    elif menu == "Schedule Management":

        st.subheader("Class Schedule")

        dept = st.selectbox("Department",["CSE","ECE","MECH"])
        subject = st.text_input("Subject")
        time = st.text_input("Time")

        if st.button("Add Schedule"):

            if not os.path.exists(SCHEDULE_FILE):
                schedule = pd.DataFrame(columns=["department","subject","time"])
            else:
                schedule = pd.read_csv(SCHEDULE_FILE)

            new = pd.DataFrame([{
                "department":dept,
                "subject":subject,
                "time":time
            }])

            schedule = pd.concat([schedule,new],ignore_index=True)

            schedule.to_csv(SCHEDULE_FILE,index=False)

            st.success("Schedule Added")

        if os.path.exists(SCHEDULE_FILE):

            st.write("### Current Schedule")

            st.dataframe(pd.read_csv(SCHEDULE_FILE))

    elif menu == "AI Assistant":

        st.subheader("🤖 AI Teaching Assistant")

        st.write("Ask questions about students performance")

        question = st.text_input("Ask AI")

        if st.button("Get Answer"):

            answer = teacher_ai_answer(question)

            st.success(answer)