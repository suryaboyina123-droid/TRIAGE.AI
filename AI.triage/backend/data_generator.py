import pandas as pd
import numpy as np
import random

def generate_data(n=1000):
    data = []

    for i in range(n):
        age = random.randint(1, 90)
        bp = random.randint(90, 180)
        hr = random.randint(60, 140)
        temp = round(random.uniform(97, 104), 1)

        symptoms = random.choice(["chest pain", "headache", "fever", "breathing issue"])
        condition = random.choice(["diabetes", "hypertension", "none"])

        risk = 0
        if bp > 150 or hr > 120 or temp > 102:
            risk = 2
        elif bp > 130:
            risk = 1

        data.append([age, bp, hr, temp, symptoms, condition, risk])

    df = pd.DataFrame(data, columns=[
        "Age", "Blood_Pressure", "Heart_Rate",
        "Temperature", "Symptoms", "Condition", "Risk_Level"
    ])

    df.to_csv("patients.csv", index=False)

generate_data()
