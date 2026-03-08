import streamlit as st
import pandas as pd

FILE="data/schedule.csv"

def schedule_module():

    st.subheader("Schedule Manager")

    subject=st.text_input("Subject")
    date=st.date_input("Date")
    time=st.time_input("Time")

    if st.button("Add Schedule"):

        df=pd.read_csv(FILE)

        new=pd.DataFrame([[subject,date,time]],columns=df.columns)

        df=pd.concat([df,new],ignore_index=True)

        df.to_csv(FILE,index=False)

        st.success("Schedule Added")

    st.dataframe(pd.read_csv(FILE))