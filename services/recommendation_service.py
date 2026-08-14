"""
recommendation_service.py

Hybrid food recommendation engine using:
- Rule-based nutritional scoring
- Random Forest ML food-quality prediction
"""

from pathlib import Path

import joblib
import pandas as pd
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Food

from config.recommendation_constants import (
    MAX_NUTRIENT_VALUES,
    FOOD_QUALITY_BONUS,
    HEALTH_WEIGHT,
    DENSITY_WEIGHT,
    QUALITY_WEIGHT,
    RELEVANCE_WEIGHT,
    EXCLUDED_CATEGORIES,
    EXCLUDED_KEYWORDS,
)


# =============================================================================
# Configuration
# =============================================================================

NUTRIENT_COLUMNS = {
    "protein_g": Food.protein_g,
    "fiber_g": Food.fiber_g,
    "calcium_mg": Food.calcium_mg,
    "iron_mg": Food.iron_mg,
    "vitamin_c_mg": Food.vitamin_c_mg,
}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "recommendation_model.joblib"


# =============================================================================
# ML Model
# =============================================================================

def load_ml_model():
    """Load the trained ML recommendation model."""

    if not MODEL_PATH.exists():
        return None

    return joblib.load(MODEL_PATH)


ML_MODEL_DATA = load_ml_model()


def predict_ml_scores(foods: list) -> dict:
    """Predict food-quality scores for multiple foods at once."""

    if not foods or ML_MODEL_DATA is None:
        return {}

    model = ML_MODEL_DATA["model"]
    features = ML_MODEL_DATA["features"]

    data = pd.DataFrame(
        [
            {
                feature: getattr(food, feature) or 0
                for feature in features
            }
            for food in foods
        ]
    )

    predictions = model.predict(data)

    return {
        food.fdc_id: round(
            max(0.0, min(float(score), 100.0)),
            2,
        )
        for food, score in zip(foods, predictions)
    }


# =============================================================================
# Food Filtering
# =============================================================================

def is_suitable_food(food) -> bool:
    """Return True when the food is suitable for recommendation."""

    if food.food_category in EXCLUDED_CATEGORIES:
        return False

    text = (
        f"{food.food_name} "
        f"{food.food_category or ''} "
        f"{food.brand_name or ''}"
    ).lower()

    return not any(
        keyword in text
        for keyword in EXCLUDED_KEYWORDS
    )


# =============================================================================
# Nutrient Density
# =============================================================================

def calculate_nutrient_density(food, nutrient: str) -> float:
    """Calculate nutrient amount per 100 calories."""

    calories = food.calories or 0
    value = getattr(food, nutrient) or 0

    if calories <= 0:
        return 0.0

    return min((value / calories) * 100, 50.0)


# =============================================================================
# Recommendation Score
# =============================================================================

def calculate_recommendation_score(
    food,
    nutrient: str,
    remaining: float,
    ml_score: float = 0.0,
) -> float:
    """Calculate the hybrid rule-based + ML recommendation score."""

    health_score = food.health_score or 0

    density = calculate_nutrient_density(
        food,
        nutrient,
    )

    quality_bonus = FOOD_QUALITY_BONUS.get(
        food.food_type,
        FOOD_QUALITY_BONUS["Other"],
    )

    value = getattr(food, nutrient) or 0

    relevance = (
        min(value / remaining, 1.0) * 100
        if remaining > 0
        else 0
    )

    rule_based_score = (
        HEALTH_WEIGHT * health_score
        + DENSITY_WEIGHT * density
        + QUALITY_WEIGHT * quality_bonus
        + RELEVANCE_WEIGHT * relevance
    )

    return round(
        0.70 * rule_based_score
        + 0.30 * ml_score,
        2,
    )


# =============================================================================
# Recommendations by Nutrient
# =============================================================================

def recommend_foods(
    deficiencies: list,
    limit: int = 5,
) -> dict:
    """Generate the best food recommendations for each deficiency."""

    if not deficiencies:
        return {}

    db: Session = SessionLocal()
    recommendations = {}

    try:
        for deficiency in deficiencies:
            nutrient = deficiency["nutrient"]
            remaining = deficiency["remaining"]

            if nutrient not in NUTRIENT_COLUMNS:
                continue

            foods = (
                db.query(Food)
                .filter(
                    NUTRIENT_COLUMNS[nutrient].isnot(None),
                    NUTRIENT_COLUMNS[nutrient] > 0,
                    NUTRIENT_COLUMNS[nutrient]
                    <= MAX_NUTRIENT_VALUES[nutrient],
                    Food.health_score >= 55,
                )
                .all()
            )

            foods = [
                food
                for food in foods
                if is_suitable_food(food)
            ]

            ml_scores = predict_ml_scores(foods)

            unique = {}

            for food in foods:
                value = getattr(food, nutrient) or 0

                recommendation_score = (
                    calculate_recommendation_score(
                        food,
                        nutrient,
                        remaining,
                        ml_scores.get(food.fdc_id, 0.0),
                    )
                )

                result = {
                    "fdc_id": food.fdc_id,
                    "food_name": food.food_name,
                    "food_category": food.food_category,
                    "food_type": food.food_type,
                    "health_score": food.health_score,
                    "recommendation_score": recommendation_score,
                    "value": round(value, 2),
                }

                key = food.food_name.strip().lower()

                if (
                    key not in unique
                    or recommendation_score
                    > unique[key]["recommendation_score"]
                ):
                    unique[key] = result

            ranked = list(unique.values())

            ranked.sort(
                key=lambda food: (
                    food["recommendation_score"],
                    food["health_score"],
                ),
                reverse=True,
            )

            recommendations[nutrient] = ranked[:limit]

        return recommendations

    finally:
        db.close()


# =============================================================================
# Merge Recommendations
# =============================================================================

def merge_recommendations(
    recommendations: dict,
) -> list:
    """Merge foods that help multiple deficient nutrients."""

    merged = {}

    for nutrient, foods in recommendations.items():

        for food in foods:

            food_id = food["fdc_id"]

            if food_id not in merged:
                merged[food_id] = {
                    "fdc_id": food_id,
                    "food_name": food["food_name"],
                    "food_category": food["food_category"],
                    "food_type": food["food_type"],
                    "health_score": food["health_score"],
                    "recommendation_score": food[
                        "recommendation_score"
                    ],
                    "helps_with": [nutrient],
                }

            elif nutrient not in merged[food_id]["helps_with"]:
                merged[food_id]["helps_with"].append(nutrient)

                merged[food_id]["recommendation_score"] += (
                    food["recommendation_score"] * 0.20
                )

    for food in merged.values():
        food["recommendation_score"] = round(
            food["recommendation_score"],
            2,
        )

    return list(merged.values())


# =============================================================================
# Final Recommendations
# =============================================================================

def get_final_recommendations(
    deficiencies: list,
    limit: int = 10,
) -> list:
    """
    Generate final ranked recommendations.

    Guarantees the best available recommendation for each
    deficient nutrient before filling remaining slots.
    """

    if not deficiencies:
        return []

    recommendations = recommend_foods(
        deficiencies,
        limit,
    )

    merged = merge_recommendations(recommendations)

    if not merged:
        return []

    selected = {}
    selected_ids = set()

    # Guarantee coverage for each deficient nutrient.
    for deficiency in deficiencies:

        nutrient = deficiency["nutrient"]

        candidates = [
            food
            for food in merged
            if nutrient in food["helps_with"]
        ]

        if not candidates:
            continue

        best_food = max(
            candidates,
            key=lambda food: (
                food["recommendation_score"],
                food["health_score"],
            ),
        )

        if best_food["fdc_id"] not in selected_ids:
            selected[best_food["fdc_id"]] = best_food
            selected_ids.add(best_food["fdc_id"])

    # Fill remaining recommendation slots.
    remaining = [
        food
        for food in merged
        if food["fdc_id"] not in selected_ids
    ]

    remaining.sort(
        key=lambda food: (
            len(food["helps_with"]),
            food["recommendation_score"],
            food["health_score"],
        ),
        reverse=True,
    )

    for food in remaining:
        if len(selected) >= limit:
            break

        selected[food["fdc_id"]] = food

    # Final ranking.
    final_recommendations = list(selected.values())

    final_recommendations.sort(
        key=lambda food: (
            len(food["helps_with"]),
            food["recommendation_score"],
            food["health_score"],
        ),
        reverse=True,
    )

    return final_recommendations[:limit]