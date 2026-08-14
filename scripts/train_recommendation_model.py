"""
train_recommendation_model.py

Train and evaluate the ML component used by NutriSense AI
to estimate food quality from nutritional features.
"""

from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import (
    KFold,
    cross_val_score,
    train_test_split,
)
from sklearn.pipeline import Pipeline


# =============================================================================
# Paths
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "food_features.parquet"
)

MODEL_DIR = PROJECT_ROOT / "models"

MODEL_PATH = (
    MODEL_DIR
    / "recommendation_model.joblib"
)


# =============================================================================
# Features
# =============================================================================

FEATURES = [
    "calories",
    "protein_g",
    "fat_g",
    "carbs_g",
    "fiber_g",
    "sugar_g",
    "sodium_mg",
    "calcium_mg",
    "iron_mg",
    "vitamin_c_mg",
    "saturated_fat_g",
    "cholesterol_mg",
]


# =============================================================================
# Load Dataset
# =============================================================================

def load_data() -> pd.DataFrame:
    """Load and validate the processed food dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_parquet(DATA_PATH)

    required_columns = FEATURES + ["health_score"]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    return df[required_columns].copy()


# =============================================================================
# Build Model
# =============================================================================

def build_model():
    """Create the Random Forest regression pipeline."""

    return Pipeline(
        [
            (
                "imputer",
                SimpleImputer(strategy="median"),
            ),
            (
                "model",
                RandomForestRegressor(
                    n_estimators=150,
                    max_depth=12,
                    min_samples_leaf=3,
                    random_state=42,
                    n_jobs=-1,
                ),
            ),
        ]
    )


# =============================================================================
# Train and Evaluate
# =============================================================================

def train_model(df: pd.DataFrame):
    """Train and evaluate the food quality prediction model."""

    X = df[FEATURES]
    y = df["health_score"]

    # -------------------------------------------------------------------------
    # Train/Test Split
    # -------------------------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
    )

    model = build_model()

    model.fit(
        X_train,
        y_train,
    )

    predictions = model.predict(X_test)

    # -------------------------------------------------------------------------
    # Test Metrics
    # -------------------------------------------------------------------------

    mae = mean_absolute_error(
        y_test,
        predictions,
    )

    rmse = mean_squared_error(
        y_test,
        predictions,
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions,
    )

    # -------------------------------------------------------------------------
    # Rounded Score Accuracy
    # -------------------------------------------------------------------------

    rounded_predictions = predictions.round()

    rounded_accuracy = (
        rounded_predictions == y_test.to_numpy()
    ).mean()

    # -------------------------------------------------------------------------
    # Baseline
    # -------------------------------------------------------------------------

    baseline_prediction = y_train.mean()

    baseline_predictions = [
        baseline_prediction
    ] * len(y_test)

    baseline_mae = mean_absolute_error(
        y_test,
        baseline_predictions,
    )

    baseline_r2 = r2_score(
        y_test,
        baseline_predictions,
    )

    # -------------------------------------------------------------------------
    # 5-Fold Cross Validation
    # -------------------------------------------------------------------------

    kfold = KFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    cv_scores = cross_val_score(
        build_model(),
        X,
        y,
        cv=kfold,
        scoring="r2",
        n_jobs=-1,
    )

    cv_mean = cv_scores.mean()
    cv_std = cv_scores.std()

    # -------------------------------------------------------------------------
    # Print Results
    # -------------------------------------------------------------------------

    print("=" * 65)
    print("NutriSense AI - Recommendation Model Evaluation")
    print("=" * 65)

    print(f"Dataset samples       : {len(df)}")
    print(f"Training samples      : {len(X_train)}")
    print(f"Testing samples       : {len(X_test)}")
    print(f"Features              : {len(FEATURES)}")

    print("\nTest Set Performance")
    print("-" * 65)
    print(f"MAE                   : {mae:.3f}")
    print(f"RMSE                  : {rmse:.3f}")
    print(f"R²                    : {r2:.3f}")
    print(
        f"Rounded Score Accuracy: "
        f"{rounded_accuracy * 100:.2f}%"
    )

    print("\nBaseline Performance")
    print("-" * 65)
    print(f"Baseline MAE          : {baseline_mae:.3f}")
    print(f"Baseline R²           : {baseline_r2:.3f}")

    print("\n5-Fold Cross Validation")
    print("-" * 65)
    print(f"CV R² Mean            : {cv_mean:.3f}")
    print(f"CV R² Std             : {cv_std:.3f}")
    print(
        f"CV R² Scores          : "
        f"{[round(score, 3) for score in cv_scores]}"
    )

    print("=" * 65)

    return model


# =============================================================================
# Save Model
# =============================================================================

def save_model(model):
    """Save the trained model and feature list."""

    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        {
            "model": model,
            "features": FEATURES,
        },
        MODEL_PATH,
    )

    print(f"\nModel saved to: {MODEL_PATH}")


# =============================================================================
# Main
# =============================================================================

def main():

    df = load_data()

    print(
        f"Loaded dataset: {df.shape[0]} foods"
    )

    model = train_model(df)

    save_model(model)


if __name__ == "__main__":
    main()