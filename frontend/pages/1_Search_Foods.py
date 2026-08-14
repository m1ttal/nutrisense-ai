import streamlit as st
import pandas as pd

from utils import search_food


st.set_page_config(
    page_title="Search Foods",
    page_icon="🔍",
    layout="wide",
)

st.title("🔍 Search Foods")
st.caption("Search the NutriSense food database and explore nutritional information.")


# ==========================================================
# Search
# ==========================================================

query = st.text_input(
    "Food name",
    placeholder="Try spinach, rice, paneer, apple...",
)

if st.button("🔍 Search", type="primary"):

    if not query.strip():
        st.warning("Please enter a food name.")
        st.stop()

    with st.spinner("Searching foods..."):
        foods = search_food(query.strip())

    if not foods:
        st.warning("No foods found. Try a different search.")
        st.stop()

    st.session_state.search_results = foods


# ==========================================================
# Results
# ==========================================================

if "search_results" in st.session_state:

    foods = st.session_state.search_results

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Foods Retrieved", len(foods))

    with col2:
        st.metric("Database", "NutriSense")


    # ------------------------------------------------------
    # Food Table
    # ------------------------------------------------------

    st.subheader("📋 Results")

    df = pd.DataFrame(foods)

    display_columns = [
        "food_name",
        "food_type",
        "food_category",
        "calories",
        "protein_g",
        "carbs_g",
        "fat_g",
        "fiber_g",
        "health_score",
    ]

    available_columns = [
        column
        for column in display_columns
        if column in df.columns
    ]

    st.dataframe(
        df[available_columns],
        width="stretch",
        hide_index=True,
    )