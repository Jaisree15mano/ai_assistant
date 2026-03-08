import streamlit as st
import pandas as pd
from modules.ai_prediction import predict_result
from modules.sentiment_analysis import analyze_feedback

def student_dashboard():

    st.title("🎓 Student Dashboard")

    menu = st.sidebar.selectbox(
        "Menu",
        ["Profile","Performance","Schedule","Give Feedback"]
    )

    students = pd.read_csv("data/students.csv")

    student = students[
        students["reg_no"] == st.session_state.student_reg
    ]

    # ---------------- PROFILE ----------------

    if menu == "Profile":

        st.write(student)

    # ---------------- PERFORMANCE ----------------

    elif menu == "Performance":

        marks = int(student["marks"].values[0])
        attendance = int(student["attendance"].values[0])

        st.metric("Marks",marks)
        st.metric("Attendance",attendance)

        prediction = predict_result(marks,attendance)

        st.success("AI Prediction: " + prediction)

    # ---------------- SCHEDULE ----------------

    elif menu == "Schedule":

        schedule = pd.read_csv("data/schedule.csv")

        dept = student["department"].values[0]

        st.write(schedule[schedule["department"]==dept])

    # ---------------- FEEDBACK ----------------

    elif menu == "Give Feedback":

        teacher = st.text_input("Teacher Name")
        subject = st.text_input("Subject")
        feedback = st.text_area("Feedback")

        if st.button("Submit"):

            sentiment = analyze_feedback(feedback)

            df = pd.read_csv("data/feedback.csv")

            new = pd.DataFrame([{
                "teacher":teacher,
                "subject":subject,
                "feedback":feedback,
                "sentiment":sentiment
            }])

            df = pd.concat([df,new])

            df.to_csv("data/feedback.csv",index=False)

            st.success("Feedback Submitted")