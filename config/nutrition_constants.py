"""
Nutrition targets and scoring configuration.
"""


# Recommended daily intake for an average healthy adult.
RDI = {
    "calories": 2000,
    "protein_g": 50,
    "fat_g": 70,
    "carbs_g": 310,
    "fiber_g": 28,
    "sugar_g": 50,
    "sodium_mg": 2300,
    "calcium_mg": 1000,
    "iron_mg": 18,
    "vitamin_c_mg": 90,
    "saturated_fat_g": 20,
    "cholesterol_mg": 300,
}


# Target for one meal, assuming three meals per day.
MEAL_TARGET = {
    nutrient: value / 3
    for nutrient, value in RDI.items()
}


# Nutrients used to calculate the nutrition score.
SCORE_NUTRIENTS = [
    "protein_g",
    "fiber_g",
    "calcium_mg",
    "iron_mg",
    "vitamin_c_mg",
]


# Nutrients checked for deficiencies.
DEFICIENCY_NUTRIENTS = [
    "protein_g",
    "fiber_g",
    "calcium_mg",
    "iron_mg",
    "vitamin_c_mg",
]


# A nutrient is considered deficient when consumption
# is below this fraction of the meal target.
DEFICIENCY_THRESHOLD = 0.80