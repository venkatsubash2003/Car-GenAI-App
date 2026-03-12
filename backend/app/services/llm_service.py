from langchain_huggingface import HuggingFaceEndpoint
from app.core.config import settings


def get_llm():
    return HuggingFaceEndpoint(
        repo_id=settings.HF_MODEL_ID,
        huggingfacehub_api_token=settings.HF_TOKEN,
        task="text-generation",
        max_new_tokens=300,
        temperature=0.2,
    )


def generate_summary(user_input, top_cars):
    try:
        llm = get_llm()

        car_lines = []
        for car in top_cars:
            car_lines.append(
                f"{car['brand']} {car['model']} ({car['year']}), "
                f"{car['condition']}, price ${car['price']}, "
                f"type {car['car_type']}, fuel {car['fuel_type']}, "
                f"transmission {car['transmission']}, features {car['features']}, "
                f"score {car['score']}"
            )

        prompt = f"""
You are a helpful car recommendation assistant.

User preferences:
- Budget: {user_input.budget}
- Condition: {user_input.condition}
- Car type: {user_input.car_type}
- Fuel type: {user_input.fuel_type}
- Transmission: {user_input.transmission}
- Seats: {user_input.seats}
- Preferred brands: {user_input.preferred_brands}
- Must have features: {user_input.must_have_features}
- Max mileage for used car: {user_input.max_mileage_used_car}
- User note: {user_input.user_note}

Top car options:
{chr(10).join(car_lines)}

Write a short summary in 5-6 lines explaining which cars are best and why.
"""
        response = llm.invoke(prompt)
        return response.strip()

    except Exception:
        names = [f"{car['brand']} {car['model']}" for car in top_cars[:3]]
        return (
            f"Top matches based on your filters are {', '.join(names)}. "
            f"These were selected using budget, condition, car type, feature match, "
            f"and mileage-based scoring."
        )


def generate_match_reason(user_input, car):
    try:
        llm = get_llm()

        prompt = f"""
You are a helpful car recommendation assistant.

User preferences:
- Budget: {user_input.budget}
- Condition: {user_input.condition}
- Car type: {user_input.car_type}
- Fuel type: {user_input.fuel_type}
- Transmission: {user_input.transmission}
- Seats: {user_input.seats}
- Preferred brands: {user_input.preferred_brands}
- Must have features: {user_input.must_have_features}
- Max mileage for used car: {user_input.max_mileage_used_car}
- User note: {user_input.user_note}

Car:
- Brand: {car['brand']}
- Model: {car['model']}
- Year: {car['year']}
- Condition: {car['condition']}
- Price: {car['price']}
- Type: {car['car_type']}
- Fuel type: {car['fuel_type']}
- Transmission: {car['transmission']}
- Seats: {car['seats']}
- Mileage: {car['mileage']}
- Features: {car['features']}
- Description: {car['description']}

Explain in 2-3 lines why this car matches the user.
"""
        response = llm.invoke(prompt)
        return response.strip()

    except Exception:
        reasons = []
        if car["price"] <= user_input.budget:
            reasons.append("fits your budget")
        if car["condition"].lower() == user_input.condition.lower():
            reasons.append("matches your preferred condition")
        if car["car_type"].lower() == user_input.car_type.lower():
            reasons.append("matches your selected car type")

        return (
            f"This car is a good match because it "
            f"{', '.join(reasons) if reasons else 'scored well on your filters'}. "
            f"It also offers {car['features']}."
        )