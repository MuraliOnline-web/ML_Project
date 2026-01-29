import joblib
import pandas as pd

from app.core.config import DATA_PATH, MODEL_PATH

model = None
dataframe = None


def load_resources():
    global model, dataframe

    # Load dataset
    dataframe = pd.read_csv(DATA_PATH)

    # SAME preprocessing as training
    dataframe.rename(
        columns={
            "Data": "Date",
            "Otwarcie": "Open",
            "Najwyzszy": "High",
            "Najnizszy": "Low",
            "Zamkniecie": "Close",
            "Wolumen": "Volume",
        },
        inplace=True,
    )

    dataframe["Date"] = pd.to_datetime(
        dataframe["Date"],
        dayfirst=True,
        errors="coerce",
    )

    dataframe.sort_values("Date", inplace=True)
    dataframe.reset_index(drop=True, inplace=True)

    # Load trained model (NO scaler)
    model = joblib.load(MODEL_PATH)

    print("✅ Dataset and model loaded successfully (no scaler used)")
