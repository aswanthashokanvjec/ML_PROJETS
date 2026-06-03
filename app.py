import streamlit as st
import pickle
import pandas as pd
st.title("STUDENT PERFORMANCE PREDICTION")
with open('student_performance_model.pkl','rb') as f:
    model=pickle.load(f)
    st.subheader("ENTER THE DETAILS")
    StudyHours=st.number_input(
        "Study Hours", 
        min_value=0, 
        max_value=100, 
        value=25)
    Attendance=st.number_input(
        "Attendance Percentage", 
        min_value=0, 
        max_value=100, 
        value=50)
    AssignmentsCompleted=st.number_input(
        "Assignments Completed",
        min_value=0,
        value=5)
    PreviousScore=st.number_input(
        "Previous Score",
        min_value=0,
        max_value=100,
        value=70)
    if st.button("Predict"):
        input_data=pd.DataFrame({
            'StudyHours':[StudyHours],
            'Attendance':[Attendance],
            'AssignmentsCompleted':[AssignmentsCompleted],
            'PreviousScore':[PreviousScore]
        })
        prediction=model.predict(input_data)
        st.subheader(f"Predicted Score: {prediction[0]:.2f}"
                    )
    