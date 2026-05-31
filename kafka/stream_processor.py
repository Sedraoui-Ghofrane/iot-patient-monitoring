import json
import time
from pymongo import MongoClient
from datetime import datetime
import random

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["healthcare"]
collection = db["patient_metrics"]

def detect_alert(data):
    alerts = []

    if data["heart_rate"] > 110:
        alerts.append("TACHYCARDIA")

    if data["temperature"] > 38:
        alerts.append("FEVER")

    if data["spo2"] < 92:
        alerts.append("LOW OXYGEN")

    return alerts

def process_stream():
    while True:
        data = {
            "patient_id": "P001",
            "timestamp": str(datetime.now()),
            "heart_rate": random.randint(60, 130),
            "spo2": random.randint(88, 100),
            "temperature": round(random.uniform(36.0, 40.0), 1)
        }

        data["alerts"] = detect_alert(data)

        print("Processed:", data)

        collection.insert_one(data)

        time.sleep(1)

if __name__ == "__main__":
    process_stream()