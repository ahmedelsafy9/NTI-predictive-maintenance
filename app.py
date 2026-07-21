import streamlit as st
import pandas as pd
import joblib
model = joblib.load("xgb_model.pkl")
pipeline = joblib.load("preprocessing_pipeline.pkl")
st.title("Predictive Maintenance System")
air_temp = st.number_input("Air Temperature")
process_temp = st.number_input("Process Temperature")  
rot_speed = st.number_input("Rotational Speed")
torque = st.number_input("Torque")
tool_wear = st.number_input("Tool Wear")
machine = st.selectbox(
    "Machine Type",
    ["L","M","H"]
)
if st.button("Predict"):
  prediction = model.predict(...)
  probability = model.predict_proba(...)
  st.success("Machine is Healthy")
  st.error("Machine Failure Predicted")
  st.metric(
    "Failure Probability",
    "93%"
)
