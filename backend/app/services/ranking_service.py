from app.schemas.recommendation import RecommendationInput


def score_car(car, user_input: RecommendationInput) -> float:
    score = 0.0

    # Budget score
    if car["price"] <= user_input.budget:
        score += 40
    elif car["price"] <= user_input.budget * 1.1:
        score += 20

    # Condition
    if car["condition"].lower() == user_input.condition.lower():
        score += 15

    # Car type
    if car["car_type_lower"] == user_input.car_type.lower():
        score += 15

    # Fuel type
    if user_input.fuel_type and car["fuel_type_lower"] == user_input.fuel_type.lower():
        score += 10

    # Transmission
    if user_input.transmission and car["transmission_lower"] == user_input.transmission.lower():
        score += 10

    # Seats
    if user_input.seats and int(car["seats"]) >= user_input.seats:
        score += 5

    # Brand preference
    if user_input.preferred_brands:
        brands_lower = [b.lower() for b in user_input.preferred_brands]
        if car["brand_lower"] in brands_lower:
            score += 10

    # Features
    if user_input.must_have_features:
        wanted = [f.lower() for f in user_input.must_have_features]
        matches = sum(1 for f in wanted if f in car["features_list"])
        score += matches * 5

    # Used car mileage preference
    if (
        user_input.condition.lower() == "used"
        and user_input.max_mileage_used_car is not None
    ):
        if int(car["mileage"]) <= user_input.max_mileage_used_car:
            score += 10
        else:
            score -= 10

    return round(score, 2)