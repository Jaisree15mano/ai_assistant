import pandas as pd
import streamlit as st
import os

FILE = "data/feedback.csv"

def give_feedback():

    users = pd.read_csv("data/users.csv")

    teachers = users[users["role"]=="teacher"]["name"].tolist()

    teacher = st.selectbox("Select Teacher", teachers)

    subject = st.text_input("Subject")

    feedback = st.text_area("Feedback")

    if st.button("Submit Feedback"):

        if os.path.exists(FILE):
            df = pd.read_csv(FILE)
        else:
            df = pd.DataFrame(columns=["teacher","subject","feedback"])

        new = pd.DataFrame(
            [[teacher,subject,feedback]],
            columns=["teacher","subject","feedback"]
        )

        df = pd.concat([df,new],ignore_index=True)

        df.to_csv(FILE,index=False)

        st.success("Feedback Submitted")