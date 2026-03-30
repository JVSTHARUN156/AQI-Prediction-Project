from flask import Flask, request, jsonify
from prediction_1 import predict_aqi

app = Flask(__name__)

REQUIRED_FIELDS = [
    "Date", "City", "CO", "CO2", "NO2", "SO2", "O3", "PM2.5", "PM10"
]

@app.route("/")
def home():
    return "Flask API is running successfully"

@app.route("/predict_aqi", methods=["POST"])
def predict():
    data = request.get_json()

    for field in REQUIRED_FIELDS:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        aqi = predict_aqi(data)
        return jsonify({"predicted_AQI": round(aqi, 2)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500



{
  "Date": "2025-01-01 13:00:00",
  "City": "Brasília",
  "CO": 820,
  "CO2": 300,
  "NO2": 41,
  "SO2": 6,
  "O3": 55,
  "PM2.5": 28,
  "PM10": 61
}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
