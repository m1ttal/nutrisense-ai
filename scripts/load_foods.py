import pandas as pd
import numpy as np

from app.database import SessionLocal
from app.models import Food
from config.config import FOOD_DATA_PATH


# Load processed dataset
df = pd.read_parquet(FOOD_DATA_PATH)

# Convert NaN values to None
df = df.replace({np.nan: None})

print(f"Loaded {len(df)} foods")


db = SessionLocal()

try:
    # Replace existing records
    db.query(Food).delete()
    db.commit()

    foods = [
        Food(
            fdc_id=int(row.fdc_id),
            food_name=row.food_name,
            food_type=row.food_type,
            food_category=row.food_category,
            calories=row.calories,
            protein_g=row.protein_g,
            fat_g=row.fat_g,
            carbs_g=row.carbs_g,
            fiber_g=row.fiber_g,
            sugar_g=row.sugar_g,
            sodium_mg=row.sodium_mg,
            calcium_mg=row.calcium_mg,
            iron_mg=row.iron_mg,
            vitamin_c_mg=row.vitamin_c_mg,
            saturated_fat_g=row.saturated_fat_g,
            cholesterol_mg=row.cholesterol_mg,
            health_score=row.health_score,
            brand_name=row.brand_name,
        )
        for row in df.itertuples(index=False)
    ]

    if foods:
        db.bulk_save_objects(foods)
        db.commit()

    print(
        f"Successfully inserted {len(foods)} foods into the database."
    )

except Exception as e:
    db.rollback()
    print(f"Error: {e}")

finally:
    db.close()