import streamlit as st
from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://localhost:27017/")
db = client["healthcare"]
collection = db["patient_metrics"]

st.title("🏥 IoT Patient Monitoring System")

data = list(collection.find().sort("timestamp", -1).limit(50))

df = pd.DataFrame(data)

st.subheader("Live Patient Data")
st.dataframe(df)

st.subheader("Alerts")
alerts = df[df["alerts"].astype(str) != "[]"]
st.write(alerts[["patient_id", "heart_rate", "temperature", "spo2", "alerts"]])