from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(..., description="The Predicted Insurance premium category", example="Hight")
    confidence: float = Field(..., description="Model's confidence score ranging from 0 to 1")
    class_probabilities: Dict[str, float] = Field(..., description="confidence with the probabilities")