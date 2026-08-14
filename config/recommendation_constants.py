"""
Recommendation engine configuration.
"""

MAX_NUTRIENT_VALUES = {
    "protein_g": 37.18,
    "fiber_g": 19.60,
    "calcium_mg": 944.82,
    "iron_mg": 13.39,
    "vitamin_c_mg": 167.00,
}

FOOD_QUALITY_BONUS = {
    "Vegetables": 20,
    "Fruits": 20,
    "Beans & Legumes": 18,
    "Nuts & Seeds": 18,
    "Meat & Poultry": 15,
    "Seafood": 15,
    "Dairy": 12,
    "Grains": 10,
    "Beverages": 0,
    "Other": 5,
}

HEALTH_WEIGHT = 0.50
DENSITY_WEIGHT = 0.25
QUALITY_WEIGHT = 0.15
RELEVANCE_WEIGHT = 0.10

EXCLUDED_CATEGORIES = {
    "Baby Foods",
    "Alcohol",
    "Weight Control",
    "Restaurant Foods",
    "Fast Foods",
    "Water",
    "Herbal Supplements",
    "Dietary Supplements",
    "Sports Nutrition",
}

EXCLUDED_KEYWORDS = {
    "baby",
    "formula",
    "supplement",
    "powder",
    "superfood",
    "herbal",
    "vitamin",
    "candy",
    "cookie",
    "chips",
    "snack",
    "peel",
    "rind",
    "blend",
    "freeze-dried",
    "freeze dried",
    "personal pan",
    "restaurant",
    "fast food",
    "beer",
    "wine",
    "vodka",
    "whiskey",
    "rum",
    "gin",
}