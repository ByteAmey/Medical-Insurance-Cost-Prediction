from pathlib import Path
import joblib
import pandas as pd
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "training" / "saved_models" / "insurance_model.pkl"

app = FastAPI()
model = joblib.load(MODEL_PATH)

class Person(BaseModel):
    age: int
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str

SEX = {"male": 0, "female": 1}
SMOKER = {"no": 0, "yes": 1}
REGION = {"southeast": 0, "southwest": 1, "northeast": 2, "northwest": 3}

@app.get("/")
def home():
    return {"message": "Insurance cost API is running. Go to /docs to try it."}

@app.post("/predict")
def predict(person: Person):
    data = pd.DataFrame([[
        person.age,
        SEX[person.sex],
        person.bmi,
        person.children,
        SMOKER[person.smoker],
        REGION[person.region],
    ]], columns=["age", "sex", "bmi", "children", "smoker", "region"])

    cost = model.predict(data)[0]
    return {"predicted_cost": round(float(cost), 2)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)