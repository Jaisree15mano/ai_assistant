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

    student = students[students["reg_no"].astype(str).str.strip().str.lower() == str(st.session_state.student_reg).strip().lower()]
    if student.empty:
        st.error("Student record not found")
        st.stop()

    marks = int(student["marks"].values[0])
    attendance = int(student["attendance"].values[0])

    
    # ---------------- PROFILE ----------------

    if menu == "Profile":

        name = student["name"].values[0]
        reg = student["reg_no"].values[0]
        dept = student["department"].values[0]
        marks = student["marks"].values[0]
        attendance = student["attendance"].values[0]

        st.markdown(f"""
        <div style="background-color:#E3F2FD;padding:20px;border-radius:15px;">
            <h2 style="color:#0D47A1;">🎓 Student Profile</h2>
            <p><b>Name:</b> {name}</p>
            <p><b>Register No:</b> {reg}</p>
            <p><b>Department:</b> {dept}</p>
            <p><b>Marks:</b> {marks}</p>
            <p><b>Attendance:</b> {attendance}%</p>
        </div>
        """, unsafe_allow_html=True)
    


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

        teachers = pd.read_csv("data/teachers.csv")
        teacher_list = teachers["name"].tolist()
        teacher = st.selectbox("Select Teacher", teacher_list)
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