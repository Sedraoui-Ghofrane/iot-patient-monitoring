import random
import time
import json
from datetime import datetime

def generate_data():
    return {
        "patient_id": "P001",
        "timestamp": str(datetime.now()),
        "heart_rate": random.randint(60, 130),
        "spo2": random.randint(88, 100),
        "temperature": round(random.uniform(36.0, 40.0), 1)
    }

if __name__ == "__main__":
    while True:
        data = generate_data()
        print(json.dumps(data))
        time.sleep(1)