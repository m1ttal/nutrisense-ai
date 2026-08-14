"""
food_service.py

Database operations for food data.
"""

from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Food


def search_food(query: str, limit: int = 20) -> list:
    """
    Search foods by name.
    """

    query = query.strip()

    if not query:
        return []

    db: Session = SessionLocal()

    try:
        return (
            db.query(Food)
            .filter(Food.food_name.ilike(f"%{query}%"))
            .limit(limit)
            .all()
        )
    finally:
        db.close()


def get_food(fdc_id: int):
    """
    Get a food by USDA FDC ID.
    """

    db: Session = SessionLocal()

    try:
        return (
            db.query(Food)
            .filter(Food.fdc_id == fdc_id)
            .first()
        )
    finally:
        db.close()


def get_foods(fdc_ids: list[int]) -> list:
    """
    Get multiple foods by FDC IDs.
    """

    if not fdc_ids:
        return []

    db: Session = SessionLocal()

    try:
        return (
            db.query(Food)
            .filter(Food.fdc_id.in_(fdc_ids))
            .all()
        )
    finally:
        db.close()