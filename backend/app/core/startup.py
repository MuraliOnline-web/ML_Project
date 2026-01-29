import joblib
import pandas as pd

from app.core.config import DATA_PATH, MODEL_PATH, SCALER_PATH

model = None
scaler = None
dataframe = None


def load_resources():
    global model, scaler, dataframe

    # Load dataset from external path
    dataframe = pd.read_csv(DATA_PATH)

    # SAME preprocessing as training
    dataframe.rename(columns={
        "Data": "Date",
        "Otwarcie": "Open",
        "Najwyzszy": "High",
        "Najnizszy": "Low",
        "Zamkniecie": "Close",
        "Wolumen": "Volume"
    }, inplace=True)

    dataframe["Date"] = pd.to_datetime(
        dataframe["Date"],
        dayfirst=True,
        errors="coerce"
    )

    dataframe.sort_values("Date", inplace=True)
    dataframe.reset_index(drop=True, inplace=True)

    # Load trained model & scaler
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    print("✅ Dataset, model, and scaler loaded successfully")
