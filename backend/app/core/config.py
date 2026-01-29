import os

# Absolute dataset path (outside backend)
DATA_PATH = r"C:\aapl_us_d (1).csv"

# Base directory: backend/app
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Trained model path
MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")