from fastapi import APIRouter, HTTPException
from app.schemas.prediction import PredictionRequest
from app.services.predictor import predict_next

router = APIRouter(prefix="/predict", tags=["Prediction"])


@router.post("")
def predict(request: PredictionRequest):
    try:
        prediction = predict_next(request.features)
        return {
            "prediction": prediction
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
