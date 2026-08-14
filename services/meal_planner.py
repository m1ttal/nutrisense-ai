"""
meal_planner.py

Generate a simple meal plan from food recommendations.
"""


def generate_meal_plan(recommendations, max_foods=5):
    """
    Generate a meal plan that covers as many deficient
    nutrients as possible using the recommended foods.

    Foods that cover multiple deficiencies are preferred.
    """

    if not recommendations:
        return {
            "meal_plan": [],
            "covered_nutrients": [],
        }

    remaining = {
        nutrient
        for food in recommendations
        for nutrient in food.get("helps_with", [])
    }

    meal_plan = []
    covered = set()

    while remaining and len(meal_plan) < max_foods:

        best_food = None
        best_new_nutrients = set()
        best_key = None

        for food in recommendations:
            if any(
                item["food_name"] == food["food_name"]
                for item in meal_plan
            ):
                continue

            new_nutrients = (
                set(food.get("helps_with", []))
                & remaining
            )

            if not new_nutrients:
                continue

            key = (
                len(new_nutrients),
                food.get("recommendation_score", 0),
                food.get("health_score", 0),
            )

            if best_key is None or key > best_key:
                best_food = food
                best_new_nutrients = new_nutrients
                best_key = key

        if best_food is None:
            break

        meal_plan.append(
            {
                "food_name": best_food["food_name"],
                "food_category": best_food["food_category"],
                "food_type": best_food["food_type"],
                "health_score": best_food["health_score"],
                "recommendation_score": round(
                    best_food["recommendation_score"],
                    2,
                ),
                "covers": sorted(best_new_nutrients),
            }
        )

        covered.update(best_new_nutrients)
        remaining -= best_new_nutrients

    return {
        "meal_plan": meal_plan,
        "covered_nutrients": sorted(covered),
    }