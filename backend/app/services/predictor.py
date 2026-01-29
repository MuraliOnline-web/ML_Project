import numpy as np
from app.core.startup import model, scaler

FEATURES = ["Open", "High", "Low", "Close", "Volume"]


def predict_next(features: list):
    arr = np.array(features)
    arr_scaled = scaler.transform(arr)
    prediction = model.predict(arr_scaled)
    return prediction