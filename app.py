import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('model.pkl', 'rb'))
df = pd.read_csv('bengaluru_house_prices.csv')

st.title("🏠 Bengaluru House Price Prediction")

location = st.selectbox("📍 Location", sorted(df['location'].dropna().unique()))
size = st.selectbox("🛏️ Size", sorted(df['size'].dropna().unique()))
total_sqft = st.number_input("📐 Total Sqft", min_value=300, value=1000)
bath = st.number_input("🚿 Bath", min_value=1, value=2)
balcony = st.number_input("🌿 Balcony", min_value=0, value=1)

if st.button("🔮 Predict Price"):
    input_df = pd.DataFrame([{
        'location': location,
        'size': int(size.split()[0]),
        'total_sqft': total_sqft,
        'bath': bath,
        'balcony': balcony
    }])
    price = model.predict(input_df)[0]
    st.success(f"💰 Price: {price:.2f} Lakhs")