import pandas as pd
import joblib
from preprocessing import preprocess_data

model = joblib.load("artifacts/model.pkl")
scaler = joblib.load("artifacts/scaler.pkl")
imputer = joblib.load("artifacts/imputer.pkl")

def predict_aqi(payload: dict) -> float:
    df = pd.DataFrame([payload])
    X = preprocess_data(df, scaler=scaler, imputer=imputer, training=False)
    prediction = model.predict(X)
    return float(prediction[0])
