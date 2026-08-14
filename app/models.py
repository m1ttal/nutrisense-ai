from sqlalchemy import Column, Integer, Float, String

from .database import Base


class Food(Base):
    __tablename__ = "foods"

    fdc_id = Column(Integer, primary_key=True)

    food_name = Column(String, index=True, nullable=False)

    food_type = Column(String, nullable=False)

    food_category = Column(String)

    calories = Column(Float)

    protein_g = Column(Float)

    fat_g = Column(Float)

    carbs_g = Column(Float)

    fiber_g = Column(Float)

    sugar_g = Column(Float)

    sodium_mg = Column(Float)

    calcium_mg = Column(Float)

    iron_mg = Column(Float)

    vitamin_c_mg = Column(Float)

    saturated_fat_g = Column(Float)

    cholesterol_mg = Column(Float)

    health_score = Column(Integer)

    brand_name = Column(String)