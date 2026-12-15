
import streamlit as st
import pandas as pd
import joblib

# Page Configuration
st.set_page_config(
    page_title="PCOS-AI Risk Assessment",
    page_icon="🩺",
    layout="centered"
)

# Load Model
@st.cache_resource
def load_model():
    return joblib.load("pcos_model.pkl")

try:
    model_data = load_model()
    rf_user_model = model_data["model"]
    user_features = model_data["features"]
    medians = model_data.get("medians", {})
    right_median = model_data.get("right_median", medians.get("Follicle No. (R)", 0.0))
    left_median = model_data.get("left_median", medians.get("Follicle No. (L)", 0.0))

except FileNotFoundError:
    st.error("Model file not found! Please add pcos_model.pkl.")
    st.stop()
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()
# Application Title
st.title("🩺 PCOS-AI")
st.subheader("AI-Based PCOS Risk Assessment System")

st.write(
    "This application uses Machine Learning "
    "and an Expert System to identify PCOS-related risk patterns."
)

st.divider()

# User Input Form
st.header("Enter Your Information")

with st.form("pcos_form"):

    st.subheader("Menstrual Information")

    cycle = st.selectbox(
        "Is your menstrual cycle irregular?",
        ["No", "Yes"]
    )

    st.subheader("Symptoms")

    weight = st.selectbox(
        "Have you experienced weight gain?",
        ["No", "Yes"]
    )

    skin = st.selectbox(
        "Do you have skin darkening?",
        ["No", "Yes"]
    )

    hair = st.selectbox(
        "Do you have excess hair growth?",
        ["No", "Yes"]
    )

    pimples = st.selectbox(
        "Do you have pimples?",
        ["No", "Yes"]
    )

    fast_food = st.selectbox(
        "Do you frequently eat fast food?",
        ["No", "Yes"]
    )

    st.subheader("Physical Information")

    bmi = st.number_input(
        "Enter your BMI",
        min_value=0.1,
        max_value=100.0,
        value=22.0,
        step=0.1
    )

    st.subheader("Follicle Information")

    right = st.number_input(
        "Right Follicle Count (Optional: 0 means unknown)",
        min_value=0,
        value=0
    )

    left = st.number_input(
        "Left Follicle Count (Optional: 0 means unknown)",
        min_value=0,
        value=0
    )

    submit = st.form_submit_button(
        "Assess PCOS Risk"
    )

# Prediction
if submit:

    # Convert user input into numerical values

    cycle_value = 4 if cycle == "Yes" else 2

    weight_value = 1 if weight == "Yes" else 0
    skin_value = 1 if skin == "Yes" else 0
    hair_value = 1 if hair == "Yes" else 0
    pimples_value = 1 if pimples == "Yes" else 0
    fast_food_value = 1 if fast_food == "Yes" else 0

    # Optional Follicle Values

    right_value = (
        float(right) if right > 0 else right_median
    )

    left_value = (
        float(left) if left > 0 else left_median
    )

    # Create User DataFrame

    user_data = pd.DataFrame([[
        cycle_value,
        weight_value,
        skin_value,
        hair_value,
        pimples_value,
        fast_food_value,
        bmi,
        right_value,
        left_value
    ]], columns=user_features)

    # Machine Learning Prediction

    prediction = rf_user_model.predict(user_data)

    # Expert System

    user_factors = []

    if cycle_value == 4:
        user_factors.append("Irregular menstrual cycle")

    if weight_value == 1:
        user_factors.append("Weight gain")

    if skin_value == 1:
        user_factors.append("Skin darkening")

    if hair_value == 1:
        user_factors.append("Excess hair growth")

    if pimples_value == 1:
        user_factors.append("Pimples")

    if fast_food_value == 1:
        user_factors.append("Frequent fast food consumption")

    if bmi >= 25:
        user_factors.append("Higher BMI")

    if right_value >= 10:
        user_factors.append("Higher right follicle count")

    if left_value >= 10:
        user_factors.append("Higher left follicle count")

    # Calculate Risk Level

    score = len(user_factors)

    if score >= 5:
        risk_level = "High Risk"

    elif score >= 3:
        risk_level = "Moderate Risk"

    else:
        risk_level = "Low Risk"

    # Display Results

    st.divider()

    st.header("PCOS-AI Assessment Result")

    st.subheader("Machine Learning Result")

    if prediction[0] == 1:
        st.warning("Higher PCOS Risk Pattern Detected")
    else:
        st.success("Lower PCOS Risk Pattern Detected")

    st.subheader("Expert System Result")

    if risk_level == "High Risk":
        st.error(risk_level)

    elif risk_level == "Moderate Risk":
        st.warning(risk_level)

    else:
        st.success(risk_level)

    st.write("Number of Detected Factors:", score)

    st.subheader("Detected Factors")

    if user_factors:

        for factor in user_factors:
            st.write("•", factor)

    else:
        st.write("No factors detected by the rule-based system.")

    # Final Result

    st.divider()

    st.header("Final Result")

    st.write(
        "Machine Learning Prediction:",
        "Higher Risk Pattern" if prediction[0] == 1
        else "Lower Risk Pattern"
    )

    st.write("Expert System Risk:", risk_level)

    st.write("Detected Factors:", user_factors)

    st.info(
        "Disclaimer: This application is an educational "
        "risk-pattern assessment tool. It is not a medical "
        "diagnosis or a substitute for professional medical advice."
    )

# Footer

st.divider()

st.caption("PCOS-AI | Machine Learning + Expert System")
st.caption("Developed for Academic Project")
