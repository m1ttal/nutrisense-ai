NutriSense AI analyzes meals to evaluate their nutritional content, identify nutrient deficiencies, and recommend suitable foods to address those gaps. The system achieves this through nutritional data analysis, machine learning, and an intelligent recommendation engine.


NutriSense-AI/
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



1. Problem Statement

Users often lack a simple way to understand the nutritional quality of their meals, identify nutrient deficiencies, and choose suitable foods to improve them.

2. Objectives
Analyze meal nutritional content.
Calculate a nutrition score.
Detect nutrient deficiencies.
Recommend suitable foods.
Generate a simple meal plan.
Use ML to improve food-quality scoring.
3. System Architecture

Dataset → Data Processing → SQLite Database → FastAPI Backend → ML + Recommendation Engine → Streamlit Frontend

4. Technologies Used
Python
Pandas, NumPy, PyArrow
SQLite + SQLAlchemy
FastAPI + Uvicorn
Scikit-learn + Joblib
Streamlit
Jupyter Notebook
5. Where AI/ML is Used

A Random Forest Regression model predicts the health score of foods using 12 nutritional features. The predicted score is combined with rule-based factors to generate the final food recommendation score.

6. Methodology / Workflow
Load and preprocess food data.
Store 37,781 foods in the database.
User searches and builds a meal.
Nutrition values are calculated based on quantity.
Nutrition score is calculated.
Nutrient deficiencies are identified.
Suitable foods are filtered and ranked.
ML and rule-based scores are combined.
A meal plan is generated from the recommendations.
7. ML Model & Evaluation

Model: Random Forest Regressor
Features: 12 nutritional features
Training: 30,224 samples
Testing: 7,557 samples

Metric	Result
MAE	0.014
RMSE	0.228
R²	0.999
Rounded Score Accuracy	99.38%
5-Fold CV R²	1.000 ± 0.000
8. Frontend Pages

Three Streamlit pages were developed:

🏠 Home — project overview and key statistics.
🔍 Search Foods — search and view food information.
🍽️ Meal Analyzer — analyze meals, deficiencies, recommendations, and meal plans.
9. Results

The system successfully:

Analyzes meals and calculates nutritional values.
Identifies nutrient deficiencies.
Provides ranked food recommendations.
Generates meal plans covering multiple deficiencies.
Integrates an ML-based food-quality prediction component.
10. Limitations
Health score depends on the available dataset.
Recommendations are based primarily on nutritional information.
Individual dietary requirements are not personalized.
The system does not account for medical conditions or allergies.
ML performance is very high because the target health score is strongly related to the nutritional features.
11. Future Scope
Personalized recommendations based on age, goals, and dietary preferences.
Allergy and dietary-restriction support.
Larger and more diverse food datasets.
More advanced recommendation/AI models.
User profiles and historical meal tracking.
Mobile application integration.
12. Conclusion

NutriSense AI provides an end-to-end nutrition intelligence system that combines nutritional analysis, rule-based recommendations, and machine learning to help users understand their meals and make better food choices
