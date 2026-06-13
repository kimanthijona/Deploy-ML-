from fastapi import FastAPI
import joblib
import numpy as np
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")

model = joblib.load(MODEL_PATH)

class_names = np.array(["setosa", "versicolor", "virginica"])


@app.get("/")
def read_root():
    return {"message": "Iris Model API is running"}


@app.post("/predict")
def predict(data: dict):
    features = np.array(data["features"]).reshape(1, -1)

    prediction = model.predict(features)

    return {
        "prediction": class_names[int(prediction[0])]
    }