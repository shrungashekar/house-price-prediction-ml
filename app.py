
import streamlit as st
import pandas as pd
import joblib

# Load the saved model and feature names
model = joblib.load('house_price_model.pkl')
features = joblib.load('house_price_features.pkl')

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Application heading
st.title("🏠 House Price Prediction")
st.write(
    "Enter the house details below to estimate its market price."
)

st.divider()

st.subheader("Enter House Details")

# Input fields
sqft_living = st.number_input(
    "Living Area (sqft)",
    min_value=100,
    max_value=15000,
    value=2000
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=0,
    max_value=15,
    value=3
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=0.0,
    max_value=10.0,
    value=2.0,
    step=0.25
)

sqft_lot = st.number_input(
    "Lot Area (sqft)",
    min_value=100,
    max_value=1000000,
    value=5000
)

floors = st.selectbox(
    "Number of Floors",
    [1.0, 1.5, 2.0, 2.5, 3.0]
)

waterfront = st.selectbox(
    "Waterfront Property",
    [0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No"
)

view = st.slider("View Rating", 0, 4, 0)

condition = st.slider("House Condition", 1, 5, 3)

grade = st.slider("Construction Grade", 1, 13, 7)

sqft_above = st.number_input(
    "Area Above Ground (sqft)",
    min_value=100,
    max_value=15000,
    value=1500
)

sqft_basement = st.number_input(
    "Basement Area (sqft)",
    min_value=0,
    max_value=5000,
    value=500
)

yr_renovated = st.number_input(
    "Year Renovated (0 if never renovated)",
    min_value=0,
    max_value=2026,
    value=0
)

sqft_living15 = st.number_input(
    "Average Living Area of Nearby Houses (sqft)",
    min_value=100,
    max_value=15000,
    value=2000
)

sqft_lot15 = st.number_input(
    "Average Lot Area of Nearby Houses (sqft)",
    min_value=100,
    max_value=1000000,
    value=5000
)

lat = st.number_input(
    "Latitude",
    min_value=47.0,
    max_value=48.0,
    value=47.5,
    format="%.6f"
)

long = st.number_input(
    "Longitude",
    min_value=-123.0,
    max_value=-121.0,
    value=-122.2,
    format="%.6f"
)

house_age = st.number_input(
    "House Age (Years)",
    min_value=0,
    max_value=200,
    value=20
)

st.divider()

# Prediction button
if st.button("Predict House Price", type="primary"):

    # Arrange inputs in the exact training feature order
    input_data = pd.DataFrame([{
        'sqft_living': sqft_living,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'sqft_lot': sqft_lot,
        'floors': floors,
        'waterfront': waterfront,
        'view': view,
        'condition': condition,
        'grade': grade,
        'sqft_above': sqft_above,
        'sqft_basement': sqft_basement,
        'yr_renovated': yr_renovated,
        'sqft_living15': sqft_living15,
        'sqft_lot15': sqft_lot15,
        'lat': lat,
        'long': long,
        'house_age': house_age
    }])

    # Ensure the columns match model training order
    input_data = input_data[features]

    # Predict price
    prediction = model.predict(input_data)[0]

    st.success("Prediction generated successfully!")

    st.subheader("Estimated House Price")

    st.metric(
        label="Predicted Price",
        value=f"${prediction:,.2f}"
    )

    st.caption(
        "This is an estimate based on the trained model, "
        "not a guaranteed market price."
    )

st.divider()

st.caption(
    "Machine Learning Project | Random Forest Regression | "
    "King County House Sales Dataset"
)
