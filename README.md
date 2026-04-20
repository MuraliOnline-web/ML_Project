# ML Project

Stock price prediction project built around a FastAPI backend and a Jupyter notebook-based training workflow. The repository currently focuses on forecasting Apple stock prices using historical OHLCV data, engineered technical features, and a pre-trained machine learning model.

## Overview

The project has two major parts:

1. `Multi-Horizon_Stock1.ipynb` - the main notebook used to explore the dataset, engineer features, train models, evaluate a baseline, and export the best model.
2. `backend/` - a FastAPI service that loads the trained model and the historical dataset at startup, then exposes API endpoints for health checks, historical data, and prediction requests.

The backend is designed to reuse the exact preprocessing and feature engineering used during training so that inference matches the model's expectations.

## Repository Structure

```text
ML_Project/
  Multi-Horizon_Stock1.ipynb
  backend/
    baseline_rmse.txt
    README.md
    requirements.txt
    run.py
    app/
      main.py
      api/
        routes/
          health.py
          history.py
          predict.py
      core/
        config.py
        logger.py
        startup.py
      data/
      models/
      schemas/
        prediction.py
      services/
        data_loader.py
        predictor.py
      utils/
        helpers.py
```

Some folders are currently placeholders and contain no implemented logic in the workspace snapshot, including `backend/app/data`, `backend/app/models`, and `backend/app/utils`.

## What the Project Does

The project predicts the next stock price from recent market features. The backend uses a model trained on Apple stock data and a small feature set built from recent values and rolling indicators.

The key engineered features used by both the notebook and backend are:

- `Open`
- `High`
- `Low`
- `Volume`
- `MA_5`
- `MA_10`
- `Daily_Return`
- `Volatility_10`

The inference API accepts five input values in this order:

```text
[Open, High, Low, Close, Volume]
```

The backend appends the submitted row to the loaded historical dataframe, recomputes the rolling indicators, and then runs the model on the latest engineered row.

## Notebook Workflow

The notebook is the source of the training and experimentation workflow. Based on the notebook contents, it includes:

- dataset loading from `C:\aapl_us_d (1).csv`
- column normalization from Polish source names to English names
- date parsing and sorting
- moving average features (`MA_5`, `MA_10`)
- daily return calculation
- 10-day volatility calculation
- feature/target split with `Close` as the prediction target
- time-based train/test split without shuffling
- baseline random forest training and evaluation
- recursive forecasting for multiple horizons
- market-hours validation helpers
- trading-day conversion helpers
- interactive menu-driven prediction flow
- model export to `backend/app/models/best_model.pkl`

The notebook also includes multi-horizon forecasting examples such as 1 day, 1 week, 1 month, 3 months, 6 months, and 12 months.

## Backend Architecture

### Application Entry Point

The FastAPI app is created in `backend/app/main.py` and started from `backend/run.py`.

On startup, the application calls `load_resources()` to:

- read the CSV dataset
- rename the source columns to the expected English schema
- parse and sort the `Date` column
- load the trained model from `backend/app/models/best_model.pkl`

### API Routes

The backend exposes three routers:

- `GET /health` - simple status check returning `{ "status": "OK" }`
- `GET /history` - returns historical rows from the loaded dataframe as JSON records
- `POST /predict` - accepts input features and returns the predicted price

### Data Loading

The active dataset path is defined in `backend/app/core/config.py`:

```python
DATA_PATH = r"C:\aapl_us_d (1).csv"
```

This is an absolute Windows path outside the backend folder. The backend will fail to start correctly if the file is not available at that location.

### Model Loading

The trained model path is also defined in `backend/app/core/config.py`:

```python
MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")
```

At inference time, the backend expects a serialized scikit-learn model at that location.

## API Details

### Health Check

`GET /health`

Response:

```json
{ "status": "OK" }
```

### Historical Data

`GET /history`

Returns the last 200 rows by default from the loaded dataframe, serialized as a list of records.

### Prediction

`POST /predict`

Request body:

```json
{
  "features": [255.1, 256.8, 253.4, 255.9, 42100000]
}
```

The API validates that exactly five numeric values are provided, in this order:

1. `Open`
2. `High`
3. `Low`
4. `Close`
5. `Volume`

Response:

```json
{
  "prediction": [256.42]
}
```

If the model or dataset has not been loaded, or if there is not enough historical data to compute the rolling indicators, the endpoint returns an error.

## Feature Engineering Details

The backend and notebook both rely on the same rolling features:

```python
MA_5 = Close.rolling(window=5).mean()
MA_10 = Close.rolling(window=10).mean()
Daily_Return = Close.pct_change()
Volatility_10 = Daily_Return.rolling(window=10).std()
```

The backend uses these features in the same order as training:

```python
["Open", "High", "Low", "Volume", "MA_5", "MA_10", "Daily_Return", "Volatility_10"]
```

This consistency is critical. If the training feature order changes, the backend predictor must be updated at the same time.

## Dependencies

Backend dependencies are listed in `backend/requirements.txt`:

```text
fastapi==0.110.0
uvicorn[standard]==0.29.0
pydantic==2.6.4
numpy==1.26.4
pandas==2.2.1
scikit-learn==1.4.1.post1
scipy==1.12.0
joblib==1.3.2
loguru==0.7.2
```

The notebook likely depends on additional scientific Python libraries for training and visualization beyond the backend runtime requirements.

## Setup

### 1. Create and activate a virtual environment

From the `backend` folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install backend dependencies

```powershell
pip install -r requirements.txt
```

### 3. Make sure the expected assets exist

Verify the following files are available:

- the CSV referenced in `backend/app/core/config.py`
- the trained model at `backend/app/models/best_model.pkl`

If either file is missing, the backend will not load correctly.

### 4. Run the API

```powershell
python run.py
```

The service runs with Uvicorn on `http://0.0.0.0:8000` with reload enabled.

## Example Requests

### Health Check

```powershell
Invoke-RestMethod http://localhost:8000/health
```

### Historical Data

```powershell
Invoke-RestMethod http://localhost:8000/history
```

### Prediction

```powershell
$body = @{ features = @(255.1, 256.8, 253.4, 255.9, 42100000) } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://localhost:8000/predict -ContentType "application/json" -Body $body
```

## Known Constraints

- The dataset path is hardcoded to a local Windows location.
- The model file is expected at `backend/app/models/best_model.pkl`.
- The predictor requires at least enough historical rows to compute rolling features without NaNs.
- The current code is focused on one stock dataset and one inference pipeline, not a general multi-asset framework.

## Troubleshooting

If the API fails on startup, check the following first:

- `C:\aapl_us_d (1).csv` exists and is readable
- `backend/app/models/best_model.pkl` exists and was created by the notebook
- the virtual environment has all dependencies installed
- the feature order in the request matches the API contract

If prediction fails with a rolling-feature error, the input data likely does not provide enough history to compute `MA_5`, `MA_10`, or `Volatility_10` safely.

## Notes

- `backend/README.md` is currently empty, so this root README is the primary project documentation.
- `backend/baseline_rmse.txt` suggests a saved baseline evaluation metric from model experimentation.
- `backend/app/logger.py` exists in the structure, but logging is not yet surfaced in the routes shown in the current workspace snapshot.
