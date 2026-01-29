from pydantic import BaseModel, Field
from typing import List


class PredictionRequest(BaseModel):
    features: List[float] = Field(
        ...,
        min_items=5,
        max_items=5,
        description="Features in order: [Open, High, Low, Close, Volume]"
    )