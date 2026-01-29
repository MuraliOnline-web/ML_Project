import os

# Absolute dataset path (outside backend)
DATA_PATH = r"C:\aapl_us_d (1).csv"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "stock_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.pkl")