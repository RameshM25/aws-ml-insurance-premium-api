from pydantic import BaseModel, Field

class PremiumPredictionResponse(BaseModel):
    estimated_annual_premium: float = Field(..., description="The exact dollar amount predicted")
    premium_category: str = Field(..., description="Risk category: high, medium, or low")
    confidence_percent: float = Field(..., description="How confident the model is (0-100)")
    calculated_features: dict = Field(..., description="The internal features calculated by the API")
    risk_reasons: list[str] = Field(..., description="Human-readable reasons for this risk tier")
    confidence_scores: dict = Field(..., description="Raw probability scores for all categories")