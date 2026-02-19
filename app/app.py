import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("model/student_performance_model.pkl")

st.title("🎓 Student Performance Prediction App")

st.write("Enter student details to predict final score")

# Input fields
hours = st.number_input("Hours Studied per Day", min_value=0, step=1)
attendance = st.number_input("Attendance Percentage", min_value=0, max_value=100, step=1)
previous_score = st.number_input("Previous Exam Score", min_value=0, max_value=100, step=1)
assignments = st.number_input("Assignments Completed", min_value=0, max_value=5, step=1)


if st.button("Predict Final Score"):
    input_data = np.array([[hours, attendance, previous_score, assignments]])
    prediction = model.predict(input_data)
    st.success(f"Predicted Final Score: {prediction[0]:.2f}")
