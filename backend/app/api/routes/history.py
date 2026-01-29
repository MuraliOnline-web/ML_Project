from fastapi import APIRouter
from app.services.data_loader import get_history

router = APIRouter(prefix="/history", tags=["History"])


@router.get("")
def history():
    data = get_history()
    return data.to_dict(orient="records")
