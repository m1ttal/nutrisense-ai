import os
import sys

import pandas as pd
import streamlit as st

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from utils import search_food, analyze_meal


# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Meal Analyzer",
    page_icon="🍽️",
    layout="wide",
)


# ==========================================================
# Page Header
# ==========================================================

st.title("🍽️ Meal Analyzer")

st.caption(
    "Build a meal, analyze its nutrition, identify deficiencies, "
    "and get personalized food recommendations."
)


# ==========================================================
# Session State
# ==========================================================

if "meal" not in st.session_state:
    st.session_state.meal = []


# ==========================================================
# Add Foods
# ==========================================================

st.subheader("🔍 Add Foods")

query = st.text_input(
    "Search Food",
    placeholder="Example: spinach, rice, paneer, apple",
)

foods = []

if query.strip():
    foods = search_food(query.strip())


if foods:

    food_options = {
        food["food_name"]: food
        for food in foods
    }

    selected_food_name = st.selectbox(
        "Select Food",
        list(food_options.keys()),
    )

    quantity = st.number_input(
        "Quantity (grams)",
        min_value=1,
        value=100,
        step=10,
    )

    if st.button(
        "➕ Add To Meal",
        type="primary",
        use_container_width=True,
    ):

        food = food_options[selected_food_name]

        st.session_state.meal.append(
            {
                "fdc_id": food["fdc_id"],
                "food_name": food["food_name"],
                "quantity": quantity,
            }
        )

        st.success(
            f"{selected_food_name} added to the meal."
        )


elif query.strip():

    st.info(
        "No foods found. Try another search."
    )


# ==========================================================
# Current Meal
# ==========================================================

st.divider()

st.subheader("🥗 Current Meal")


if not st.session_state.meal:

    st.info(
        "No foods added yet. Search for a food above "
        "to build your meal."
    )

else:

    meal_df = pd.DataFrame(
        st.session_state.meal
    )

    st.dataframe(
        meal_df[
            [
                "food_name",
                "quantity",
            ]
        ],
        width="stretch",
        hide_index=True,
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🗑️ Clear Meal",
            use_container_width=True,
        ):

            st.session_state.meal = []

            if "analysis_result" in st.session_state:
                del st.session_state.analysis_result

            st.rerun()

    with col2:

        analyze_button = st.button(
            "🔬 Analyze Meal",
            type="primary",
            use_container_width=True,
        )


# ==========================================================
# Analyze Meal
# ==========================================================

if st.session_state.meal and analyze_button:

    with st.spinner("Analyzing your meal..."):

        try:

            result = analyze_meal(
                [
                    {
                        "fdc_id": item["fdc_id"],
                        "quantity": item["quantity"],
                    }
                    for item in st.session_state.meal
                ]
            )

            st.session_state.analysis_result = result

        except Exception as e:

            st.error(
                f"Unable to analyze the meal: {e}"
            )


# ==========================================================
# Analysis Results
# ==========================================================

if st.session_state.get("analysis_result"):

    result = st.session_state.analysis_result

    st.divider()

    st.header("📊 Nutrition Analysis")

    # ======================================================
    # Nutrition Score
    # ======================================================

    nutrition_score = result.get(
        "nutrition_score",
        0,
    )

    if nutrition_score >= 80:
        score_status = "🟢 Excellent"

    elif nutrition_score >= 60:
        score_status = "🟡 Good"

    elif nutrition_score >= 40:
        score_status = "🟠 Needs Improvement"

    else:
        score_status = "🔴 Poor"


    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Nutrition Score",
            f"{nutrition_score}/100",
        )

    with col2:

        st.metric(
            "Overall Status",
            score_status,
        )


    # ======================================================
    # Nutrition Summary
    # ======================================================

    nutrition = result.get(
        "nutrition",
        {},
    )

    st.subheader("🥗 Nutrition Summary")

    metric_data = [
        ("Calories", nutrition.get("calories", 0), "kcal"),
        ("Protein", nutrition.get("protein_g", 0), "g"),
        ("Fat", nutrition.get("fat_g", 0), "g"),
        ("Carbohydrates", nutrition.get("carbs_g", 0), "g"),
        ("Fiber", nutrition.get("fiber_g", 0), "g"),
        ("Sugar", nutrition.get("sugar_g", 0), "g"),
        ("Saturated Fat", nutrition.get("saturated_fat_g", 0), "g"),
        ("Sodium", nutrition.get("sodium_mg", 0), "mg"),
        ("Calcium", nutrition.get("calcium_mg", 0), "mg"),
        ("Iron", nutrition.get("iron_mg", 0), "mg"),
        ("Vitamin C", nutrition.get("vitamin_c_mg", 0), "mg"),
        ("Cholesterol", nutrition.get("cholesterol_mg", 0), "mg"),
    ]

    cols = st.columns(4)

    for index, (name, value, unit) in enumerate(
        metric_data
    ):

        with cols[index % 4]:

            st.metric(
                name,
                f"{value:.2f} {unit}",
            )


    # ======================================================
    # Deficiencies
    # ======================================================

    deficiencies = result.get(
        "deficiencies",
        [],
    )

    st.subheader("⚠️ Nutrient Deficiencies")

    if not deficiencies:

        st.success(
            "No significant nutrient deficiencies detected."
        )

    else:

        deficiency_data = []

        for deficiency in deficiencies:

            deficiency_data.append(
                {
                    "Nutrient": deficiency["nutrient"],
                    "Consumed": deficiency["consumed"],
                    "Target": deficiency["target"],
                    "Remaining": deficiency["remaining"],
                }
            )

        st.dataframe(
            pd.DataFrame(deficiency_data),
            width="stretch",
            hide_index=True,
        )


    # ======================================================
    # Recommendations
    # ======================================================

    recommendations = result.get(
        "recommendations",
        [],
    )

    st.subheader("💡 Recommended Foods")

    if not recommendations:

        st.info(
            "No suitable food recommendations found."
        )

    else:

        recommendation_data = []

        for food in recommendations:

            recommendation_data.append(
                {
                    "Food": food["food_name"],
                    "Type": food["food_type"],
                    "Health Score": food["health_score"],
                    "Recommendation Score": food[
                        "recommendation_score"
                    ],
                    "Helps With": ", ".join(
                        food["helps_with"]
                    ),
                }
            )

        st.dataframe(
            pd.DataFrame(recommendation_data),
            width="stretch",
            hide_index=True,
        )


    # ======================================================
    # Meal Plan
    # ======================================================

    meal_plan = result.get(
        "meal_plan",
        {},
    )

    planned_foods = meal_plan.get(
        "meal_plan",
        [],
    )

    covered_nutrients = meal_plan.get(
        "covered_nutrients",
        [],
    )

    st.subheader("🥗 Suggested Meal Plan")

    if not planned_foods:

        st.info(
            "No meal plan could be generated."
        )

    else:

        for index, food in enumerate(
            planned_foods,
            start=1,
        ):

            st.markdown(
                f"""
                **{index}. {food["food_name"]}**

                Health Score: **{food["health_score"]}**  
                Recommendation Score: **{food["recommendation_score"]}**  
                Covers: **{", ".join(food["covers"])}**
                """
            )

            if index < len(planned_foods):
                st.divider()

        st.success(
            "Covered nutrients: "
            + ", ".join(covered_nutrients)
        )