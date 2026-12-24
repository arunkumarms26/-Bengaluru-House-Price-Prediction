
import streamlit as st
import joblib
import pandas as pd
st.set_page_config(
    page_title="Bengaluru House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load model
model = joblib.load("house_price_model.pkl")

# App title
st.title("🏠 Bengaluru House Price Prediction")
st.write("Enter house details to predict the price.")

# House details
st.subheader("Enter House Details")

area_type = st.selectbox(
    "Area Type",
    ["Super built-up Area", "Built-up Area", "Plot Area", "Carpet Area"]
)

availability = st.text_input("Availability", "Ready To Move")
location = st.text_input("Location", "Whitefield")
size = st.number_input("BHK", min_value=1, max_value=10, value=2)
total_sqft = st.number_input("Total Square Feet", min_value=300, value=1200)
bath = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
balcony = st.number_input("Balconies", min_value=0, max_value=5, value=1)
society = st.text_input("Society (optional)", "")

# Prediction
if st.button("Predict House Price"):

    input_data = pd.DataFrame([{
        "area_type": area_type,
        "availability": availability,
        "location": location,
        "size": size,
        "society": society if society.strip() else None,
        "total_sqft": total_sqft,
        "bath": bath,
        "balcony": balcony
    }])

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated House Price: ₹{prediction:.2f} Lakhs")
