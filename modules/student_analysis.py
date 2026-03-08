import streamlit as st
import pandas as pd
from models.ml_model import train_model

FILE="data/students.csv"

def student_analysis():

    df=pd.read_csv(FILE)

    if len(df)==0:
        st.warning("No student data")
        return

    model=train_model(df)

    X=df[["marks","attendance"]]

    df["Prediction"]=model.predict(X)

    st.subheader("Student Performance Analysis")

    st.dataframe(df)