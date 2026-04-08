
import joblib
import numpy as np
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

model    = joblib.load("pakwheels_svm_model.pkl")
encoders = joblib.load("pakwheels_encoders.pkl")
col_map  = joblib.load("pakwheels_col_map.pkl")

app = FastAPI(title="PakWheels Price Predictor", version="1.0")

class CarFeatures(BaseModel):
    year:         int
    engine:       int
    mileage:      int
    transmission: str
    fuel:         str
    body_type:    str
    city:         str

@app.get("/")
def root():
    return {"message": "PakWheels SVM Price Predictor API is running."}

@app.post("/predict")
def predict(car: CarFeatures):
    try:
        def encode(col_key, val):
            col_name = col_map[col_key]
            le = encoders[col_name]
            if val in le.classes_:
                return le.transform([val])[0]
            return 0

        features = np.array([[
            car.year,
            car.engine,
            car.mileage,
            encode("transmission", car.transmission),
            encode("fuel",         car.fuel),
            encode("body_type",    car.body_type),
            encode("city",         car.city),
        ]])

        prediction  = int(model.predict(features)[0])
        probability = float(model.predict_proba(features)[0][prediction])
        label       = "High Price" if prediction == 1 else "Low Price"

        return {"prediction": prediction, "label": label, "confidence": round(probability, 4)}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
