from pathlib import Path


# Project paths

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

DATABASE_DIR = PROJECT_ROOT / "database"

# Dataset

FOOD_DATA_PATH = PROCESSED_DATA_DIR / "food_features.parquet"


# Database

DATABASE_URL = f"sqlite:///{DATABASE_DIR / 'nutrition.db'}"