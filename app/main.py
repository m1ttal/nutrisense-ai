from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.schemas import MealRequest

from services.food_service import search_food
from services.nutrition_service import analyze_meal
from services.recommendation_service import get_final_recommendations
from services.meal_planner import generate_meal_plan


app = FastAPI(
    title="NutriSense AI",
    version="1.0.0",
    description="Nutrition Analysis and Food Recommendation API",
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "NutriSense AI Backend Running",
        "version": "1.0.0",
    }


@app.get("/foods/search")
def food_search(query: str):
    foods = search_food(query)

    if not foods:
        return {
            "results": [],
            "message": "No foods found",
        }

    return {
        "count": len(foods),
        "results": foods,
    }


@app.post("/nutrition/analyze")
def nutrition_analysis(request: MealRequest):
    meal = [
        {
            "fdc_id": item.fdc_id,
            "quantity": item.quantity,
        }
        for item in request.foods
    ]

    result = analyze_meal(meal)

    recommendations = get_final_recommendations(
        result["deficiencies"]
    )

    meal_plan = generate_meal_plan(
        recommendations
    )

    return {
        "nutrition": result["nutrition"],
        "nutrition_score": result["nutrition_score"],
        "deficiencies": result["deficiencies"],
        "recommendations": recommendations,
        "meal_plan": meal_plan,
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }