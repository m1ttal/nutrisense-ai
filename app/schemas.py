from pydantic import BaseModel
from typing import List


class MealItem(BaseModel):
    fdc_id: int
    quantity: float


class MealRequest(BaseModel):
    foods: List[MealItem]