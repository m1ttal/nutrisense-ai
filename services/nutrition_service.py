"""
nutrition_service.py

Business logic for meal nutrition analysis.
"""

from services.food_service import get_foods
from config.nutrition_constants import (
    MEAL_TARGET,
    SCORE_NUTRIENTS,
    DEFICIENCY_THRESHOLD,
    DEFICIENCY_NUTRIENTS,
)


def get_scaling_factor(quantity: float) -> float:
    """Calculate the scaling factor for values stored per 100 g."""
    return quantity / 100


def calculate_nutrients(meal_items: list) -> dict:
    """Calculate total nutrients for a meal."""

    nutrients = {
        "calories": 0,
        "protein_g": 0,
        "fat_g": 0,
        "saturated_fat_g": 0,
        "carbs_g": 0,
        "fiber_g": 0,
        "sugar_g": 0,
        "sodium_mg": 0,
        "calcium_mg": 0,
        "iron_mg": 0,
        "vitamin_c_mg": 0,
        "cholesterol_mg": 0,
    }

    food_ids = [item["fdc_id"] for item in meal_items]
    foods = {
        food.fdc_id: food
        for food in get_foods(food_ids)
    }

    for item in meal_items:
        food = foods.get(item["fdc_id"])

        if food is None:
            continue

        factor = item["quantity"] / 100

        for nutrient in nutrients:
            nutrients[nutrient] += (
                getattr(food, nutrient) or 0
            ) * factor

    return {
        key: round(value, 2)
        for key, value in nutrients.items()
    }


def calculate_nutrition_score(nutrients: dict) -> float:
    """Calculate meal nutrition score out of 100."""

    scores = []

    for nutrient in SCORE_NUTRIENTS:
        consumed = nutrients.get(nutrient, 0)
        target = MEAL_TARGET[nutrient]

        percentage = min(consumed / target, 1.0)
        scores.append(percentage * 100)

    return round(sum(scores) / len(scores), 1)


def detect_deficiencies(nutrients: dict) -> list:
    """Detect nutrients below the configured deficiency threshold."""

    deficiencies = []

    for nutrient in DEFICIENCY_NUTRIENTS:
        target = MEAL_TARGET[nutrient]
        consumed = nutrients.get(nutrient, 0)

        if consumed < target * DEFICIENCY_THRESHOLD:
            deficiencies.append(
                {
                    "nutrient": nutrient,
                    "consumed": round(consumed, 2),
                    "target": round(target, 2),
                    "remaining": round(target - consumed, 2),
                }
            )

    return deficiencies


def analyze_meal(meal_items: list) -> dict:
    """Analyze a complete meal."""

    nutrients = calculate_nutrients(meal_items)

    return {
        "nutrition": nutrients,
        "nutrition_score": calculate_nutrition_score(nutrients),
        "deficiencies": detect_deficiencies(nutrients),
    }