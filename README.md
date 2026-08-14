# NutriSense AI

**Nutrition Analysis and Food Recommendation System**

NutriSense AI is an end-to-end nutrition intelligence application that analyzes user-defined meals, evaluates their nutritional composition, identifies potential nutrient deficiencies, and provides food recommendations and meal-plan suggestions.

The system combines **nutritional calculations, rule-based decision logic, a Random Forest regression model, a SQLite database, FastAPI, and Streamlit** into a single application workflow.

## Key Features

* **Food Search** — Search and retrieve nutritional information for foods from the processed food database.
* **Meal Analysis** — Analyze the nutritional composition of user-defined meals based on food quantities.
* **Nutrition Score** — Calculate a meal-level nutrition score based on selected nutrient targets.
* **Deficiency Detection** — Identify nutrients consumed below the configured deficiency threshold.
* **Food Recommendations** — Recommend foods that can help address identified nutritional gaps.
* **Meal-Plan Generation** — Generate food suggestions based on the nutritional requirements identified during meal analysis.
* **Machine Learning** — Random Forest regression model for estimating the dataset-provided health score from 12 nutritional features.
* **REST API** — FastAPI backend providing nutrition and food-related services.
* **Interactive Frontend** — Streamlit interface for interacting with the complete system.

## System Workflow

```text
Food Database
     │
     ▼
Data Preprocessing
     │
     ▼
SQLite Database
     │
     ├──────────────► Food Search
     │
     ▼
Meal Construction
     │
     ▼
Nutrition Analysis
     │
     ├──► Nutrition Score
     ├──► Deficiency Detection
     └──► Nutritional Gaps
              │
              ▼
      Food Recommendation
              │
              ▼
       Meal-Plan Generation
```

The machine learning component operates separately within the recommendation pipeline to estimate the health score associated with food items from their nutritional features.

## Machine Learning Component

A **Random Forest Regression** model is trained using 12 nutritional features:

* Calories
* Protein
* Fat
* Carbohydrates
* Fiber
* Sugar
* Sodium
* Calcium
* Iron
* Vitamin C
* Saturated Fat
* Cholesterol

The model is trained to estimate the `health_score` provided in the source dataset.

### Model Configuration

| Parameter                |                    Value |
| ------------------------ | -----------------------: |
| Algorithm                | Random Forest Regression |
| Number of trees          |                      150 |
| Maximum tree depth       |                       12 |
| Minimum samples per leaf |                        3 |
| Train/Test split         |                    80/20 |
| Cross-validation         |                   5-fold |

### Evaluation

On the held-out test set, the model achieved:

| Metric                 | Result |
| ---------------------- | -----: |
| MAE                    |  0.014 |
| RMSE                   |  0.228 |
| R²                     |  0.999 |
| Rounded Score Accuracy | 99.38% |

The model achieved a mean cross-validation (R^2) of approximately **1.000** across five folds.

> **Note:** The machine learning model predicts the `health_score` already provided in the source dataset. Therefore, these metrics measure how accurately the model reproduces the dataset's existing health-score values; they should not be interpreted as independent validation of the health-score definition itself.

## Dataset

The project uses the **Global Food & Nutrition Database 2026** dataset from Kaggle.

The dataset provides food-level nutritional information, including the nutritional variables used by the application and the dataset-provided `health_score`.

After preprocessing and cleaning, the project uses **37,781 food records**.

The original dataset is available at:

https://www.kaggle.com/datasets/ahsanneural/global-food-and-nutrition-database-2026

## Technology Stack

### Backend

* Python
* FastAPI
* Uvicorn
* SQLAlchemy
* SQLite

### Data Processing

* Pandas
* NumPy
* PyArrow

### Machine Learning

* Scikit-learn
* Random Forest Regression
* Joblib

### Frontend

* Streamlit

### Development

* Jupyter
* Python virtual environment
* Git/GitHub

## Project Structure

```text

nutrisense-ai/
│
│
├── app/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── config/
│   ├── config.py
│   ├── nutrition_constants.py
│   └── recommendation_constants.py
│
├── services/
│   ├── food_service.py
│   ├── nutrition_service.py
│   ├── recommendation_service.py
│   └── meal_planner.py
│
├── scripts/
│   └── load_foods.py
|   └── train_recommendation_model.py
│
├── frontend/
│   ├── Home.py
│   ├── utils.py
│   └── pages/
│       ├── 1_Search_Foods.py
│       └── 2_Meal_Analyzer.py
│
├── data/
│   └── processed/
│       └── food_features.parquet
│
├── database/
│   └── nutrition.db
│
├── models/
|    └── recommendation_model.joblib
|
├── requirements.txt
└── .gitignore
│
│
├── notebooks/
│
└── docs/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/nutrisense-ai.git
cd nutrisense-ai
```

Create and activate a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python -m venv venv
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Application

### 1. Start the FastAPI Backend

From the project root:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 2. Start the Streamlit Frontend

In a separate terminal:

```bash
streamlit run frontend/Home.py
```

The Streamlit application will open in the browser.

## Model Training

The recommendation model can be trained using:

```bash
python scripts/train_recommendation_model.py
```

The script:

1. Loads the processed food dataset.
2. Selects the 12 nutritional features.
3. Splits the data into training and testing sets.
4. Trains the Random Forest regression model.
5. Evaluates the model using MAE, RMSE, and (R^2).
6. Compares the model with a mean-value baseline.
7. Performs 5-fold cross-validation.
8. Saves the trained model using Joblib.


## Author

**Sahil Mittal**

B.Sc. (Hons.) Data Science & Artificial Intelligence
Indian Institute of Technology Guwahati

---

## License

This project was developed for academic and educational purposes.
