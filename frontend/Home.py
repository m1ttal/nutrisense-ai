import streamlit as st

st.set_page_config(
    page_title="NutriSense AI",
    page_icon="🥗",
    layout="wide",
)

# ==========================================================
# Header
# ==========================================================

st.title("🥗 NutriSense AI")

st.markdown(
    """
    **NutriSense AI** is a nutrition intelligence system that
    analyzes meals, identifies nutrient deficiencies, and
    recommends suitable foods using nutrition analysis and
    machine learning.
    """
)

st.divider()

# ==========================================================
# Key Metrics
# ==========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Foods in Database", "37,781")

with col2:
    st.metric("Nutrients Tracked", "12")

with col3:
    st.metric("AI Recommendation Engine", "Ready")

st.divider()

# ==========================================================
# Features
# ==========================================================

st.subheader("✨ What NutriSense Can Do")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        🔍 **Food Search**  
        Search and explore foods from the nutrition database.

        🍽️ **Meal Analysis**  
        Calculate the nutritional value of your meal.

        📊 **Nutrition Score**  
        Get an overall score based on key nutrients.
        """
    )

with col2:
    st.markdown(
        """
        ⚠️ **Deficiency Detection**  
        Identify nutrients that may be lacking.

        💡 **Smart Recommendations**  
        Get food recommendations based on deficiencies.

        🥗 **Meal Planner**  
        Generate a simple meal plan covering multiple deficiencies.
        """
    )

st.divider()

# ==========================================================
# How It Works
# ==========================================================

st.subheader("⚙️ How It Works")

st.markdown(
    """
    **1. Build your meal** →  
    **2. Analyze nutrition** →  
    **3. Detect deficiencies** →  
    **4. Get AI-powered recommendations** →  
    **5. Generate a meal plan**
    """
)

st.divider()

st.caption(
    "NutriSense AI • Nutrition Analysis & Intelligent Food Recommendation System"
)