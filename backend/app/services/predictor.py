import numpy as np
import pandas as pd
import app.core.startup as startup

# EXACT feature order used during training
MODEL_FEATURES = [
    "Open",
    "High",
    "Low",
    "Volume",
    "MA_5",
    "MA_10",
    "Daily_Return",
    "Volatility_10",
]


def predict_next(features: list):
    """
    features order from API:
    [Open, High, Low, Close, Volume]
    """

    if startup.model is None or startup.dataframe is None:
        raise RuntimeError("Model or data not loaded")

    if len(features) != 5:
        raise ValueError("Exactly 5 features required")

    open_p, high, low, close, volume = features

    df = startup.dataframe.copy()

    # Append latest input as a new row
    new_row = {
        "Open": open_p,
        "High": high,
        "Low": low,
        "Close": close,
        "Volume": volume,
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    # ---- Feature engineering (SAME as training) ----
    df["MA_5"] = df["Close"].rolling(window=5).mean()
    df["MA_10"] = df["Close"].rolling(window=10).mean()

    df["Daily_Return"] = df["Close"].pct_change()
    df["Volatility_10"] = df["Daily_Return"].rolling(window=10).std()

    # Take the last row (latest features)
    latest = df.iloc[-1][MODEL_FEATURES]

    # Ensure no NaNs (important for first few predictions)
    if latest.isna().any():
        raise ValueError("Not enough historical data to compute indicators")

    X = np.array(latest.values).reshape(1, -1)

    prediction = startup.model.predict(X)

    return prediction.tolist()
