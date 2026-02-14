from fastapi import FastAPI
import joblib
import pandas as pd
from department_mapper import map_department

app = FastAPI()

model = joblib.load("saved_model.pkl")

@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data])
    df = pd.get_dummies(df)

    prediction = model.predict(df)[0]
    confidence = max(model.predict_proba(df)[0])

    department = map_department(prediction, data["Symptoms"])

    return {
        "Risk_Level": int(prediction),
        "Confidence": float(confidence),
        "Department": department
    }
