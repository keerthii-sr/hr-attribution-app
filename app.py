import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('model.pkl','rb'))

st.title("👨‍💼 HR Employee Attrition Prediction")

st.write("Enter employee details")

# Inputs (example — adjust based on your dataset)
age = st.number_input("Age")
salary = st.number_input("Monthly Income")
years = st.number_input("Years at Company")
job_level = st.number_input("Job Level")

if st.button("Predict"):
    data = np.array([[age, salary, years, job_level]])
    result = model.predict(data)

    if result[0] == 1:
        st.error("Employee will leave ❌")
    else:
        st.success("Employee will stay ✅")