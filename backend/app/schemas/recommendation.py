from typing import List, Optional
from pydantic import BaseModel, Field


class RecommendationInput(BaseModel):
    budget: int = Field(..., gt=0)
    condition: str = Field(..., pattern="^(new|used)$")
    car_type: str
    transmission: Optional[str] = None
    fuel_type: Optional[str] = None
    seats: Optional[int] = None
    preferred_brands: List[str] = []
    must_have_features: List[str] = []
    max_mileage_used_car: Optional[int] = None
    user_note: Optional[str] = None


class CarRecommendation(BaseModel):
    car_name: str
    brand: str
    year: int
    condition: str
    price: int
    fuel_type: str
    transmission: str
    seats: int
    score: float
    why_it_matches: str


class RecommendationResponse(BaseModel):
    summary: str
    recommendations: List[CarRecommendation]