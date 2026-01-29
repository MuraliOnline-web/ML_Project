from fastapi import APIRouter
from app.schemas.prediction import PredictionRequest
from app.services.predictor import predict_next

router = APIRouter(prefix="/predict", tags=["Prediction"])


@router.post("")
def predict(request: PredictionRequest):
    prediction = predict_next(request.features)
    return {
        "prediction": prediction.tolist()
    }