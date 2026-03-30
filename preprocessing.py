import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

NUM_COLS = [
    "CO", "CO2", "NO2", "SO2", "O3", "PM2.5", "PM10"
]

def create_time_features(df):
   df = df[df["AQI"].notna()].copy()

   df["Date"] = pd.to_datetime(df["Date"], utc=True)
   df["hour"] = df["Date"].dt.hour
   df["day"] = df["Date"].dt.day
   df["month"] = df["Date"].dt.month
   df["dayofweek"] = df["Date"].dt.dayofweek

   return df.drop(columns=["Date", "City"], errors="ignore")

def preprocess_data(df, scaler=None, imputer=None, training=True):
    df = create_time_features(df)

    X = df.drop(columns=["AQI"], errors="ignore")

    if training:
        imputer = SimpleImputer(strategy="median")
        X[NUM_COLS] = imputer.fit_transform(X[NUM_COLS])

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        return X_scaled, scaler, imputer
    else:
        X[NUM_COLS] = imputer.transform(X[NUM_COLS])
        X_scaled = scaler.transform(X)
        return X_scaled
