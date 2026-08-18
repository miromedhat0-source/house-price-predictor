# House Price Predictor - Simple Web App
import streamlit as st
import pandas as pd
import joblib
import json
from pathlib import Path

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

st.title("🏠 House Price Predictor")
st.write("Enter property details below to get a price prediction.")

# Load model
@st.cache_resource
def load_model():
    model_path = Path("models/house_price.pkl")
    if model_path.exists():
        return joblib.load(model_path)
    return None

model = load_model()

# Load locations
@st.cache_data
def load_locations():
    locations_path = Path("models/locations.json")
    if locations_path.exists():
        with open(locations_path, "r") as f:
            return json.load(f)
    return ["mumbai", "delhi", "bangalore", "chennai", "hyderabad", "Other"]

locations = load_locations()

# Show model status
if model is None:
    st.error("❌ Model not found! Make sure 'models/house_price.pkl' exists.")
else:
    st.success("✅ Model loaded successfully!")

st.divider()

# Input fields
col1, col2 = st.columns(2)

with col1:
    location = st.selectbox("Location", locations)
    carpet_area = st.number_input("Carpet Area (sqft)", min_value=100, max_value=10000, value=750)
    bathroom = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
    balcony = st.number_input("Balconies", min_value=0, max_value=5, value=1)

with col2:
    furnishing = st.selectbox("Furnishing", ["Unfurnished", "Semi-Furnished", "Furnished", "Unknown"])
    transaction = st.selectbox("Transaction", ["Resale", "New Property", "Other"])
    status = st.selectbox("Status", ["Ready to Move", "Under Construction"])
    facing = st.selectbox("Facing", ["East", "West", "North", "South", "North - East", "Unknown"])
    ownership = st.selectbox("Ownership", ["Freehold", "Co-operative Society", "Leasehold", "Unknown"])
    car_parking = st.number_input("Parking Spaces", min_value=0, max_value=5, value=1)
    floor_num = st.number_input("Floor Number", min_value=0, max_value=50, value=5)

st.divider()

# Predict button
if st.button("💰 Predict Price", type="primary"):
    if model is None:
        st.error("Model not loaded!")
    else:
        # Create input dataframe
        input_data = pd.DataFrame([{
            'carpet_area_sqft': carpet_area,
            'floor_num': floor_num,
            'bathroom': bathroom,
            'balcony': balcony,
            'car_parking': car_parking,
            'location_grouped': location,
            'Status': status,
            'Transaction': transaction,
            'Furnishing': furnishing,
            'facing': facing,
            'Ownership': ownership
        }])
        
        try:
            prediction = model.predict(input_data)[0]
            st.success(f"💰 Predicted Price: ₹{prediction:,.0f}")
        except Exception as e:
            st.error(f"Error: {e}")