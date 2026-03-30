import pandas as pd
import sqlite3
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from preprocessing import preprocess_data

# Load dataset
conn = sqlite3.connect(r"E:\Capstone_regression\regression.db")
df = pd.read_sql_query('Select * from air_quality_index', conn)
df 


# Split dataset
train_df = df.iloc[:30000]
eval_df  = df.iloc[30000:50000]

# Preprocess
X_train, scaler, imputer = preprocess_data(train_df, training=True)
y_train = train_df["AQI"]

X_eval = preprocess_data(eval_df, scaler=scaler, imputer=imputer, training=False)
y_eval = eval_df["AQI"]

# Model
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=18,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Evaluation
preds = model.predict(X_eval)

print("MAE:", mean_absolute_error(y_eval, preds))
print("R2 :", r2_score(y_eval, preds))

# Save artifacts
os.makedirs("artifacts", exist_ok=True)

joblib.dump(model, "artifacts/model.pkl")
joblib.dump(scaler, "artifacts/scaler.pkl")
joblib.dump(imputer, "artifacts/imputer.pkl")

print("Training complete. Artifacts saved.")
