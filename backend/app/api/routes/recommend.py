from fastapi import APIRouter, HTTPException
from app.schemas.recommendation import (
    RecommendationInput,
    RecommendationResponse,
    CarRecommendation,
)
from app.services.car_service import load_cars
from app.services.ranking_service import score_car
from app.services.llm_service import generate_summary, generate_match_reason
from app.core.config import settings

router = APIRouter(prefix="/recommend", tags=["recommend"])


@router.post("", response_model=RecommendationResponse)
def recommend_cars(payload: RecommendationInput):
    df = load_cars()

    if df.empty:
        raise HTTPException(status_code=500, detail="Car dataset is empty")

    cars = df.to_dict(orient="records")

    scored = []
    for car in cars:
        score = score_car(car, payload)
        car["score"] = score
        scored.append(car)

    scored.sort(key=lambda x: x["score"], reverse=True)
    top_cars = scored[: settings.TOP_K_RESULTS]

    summary = generate_summary(payload, top_cars)

    recommendations = []
    for car in top_cars:
        reason = generate_match_reason(payload, car)
        recommendations.append(
            CarRecommendation(
                car_name=f"{car['brand']} {car['model']}",
                brand=car["brand"],
                year=int(car["year"]),
                condition=car["condition"],
                price=int(car["price"]),
                fuel_type=car["fuel_type"],
                transmission=car["transmission"],
                seats=int(car["seats"]),
                score=float(car["score"]),
                why_it_matches=reason,
            )
        )

    return RecommendationResponse(
        summary=summary,
        recommendations=recommendations,
    )