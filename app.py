

import streamlit as st
import pandas as pd
import joblib

MODEL_PATH = r"C:\Users\LENOVO\OneDrive\Documents\Python 548A\ML Final Project\Car_Price_Prediction_System\models\car_price_model.pkl"

CSV_PATH = r"C:\Users\LENOVO\OneDrive\Documents\Python 548A\ML Final Project\Car_Price_Prediction_System\car_MSRP.csv"

model = joblib.load(MODEL_PATH)
df = pd.read_csv(CSV_PATH)

st.set_page_config(page_title="Car Price Prediction", page_icon="🚗")

st.title("🚗 Car Price Prediction System")
st.write("Select your car details to predict its estimated price.")

st.subheader("Car Information")

make = st.selectbox(
    "Car Make",
    sorted(df["Make"].dropna().unique())
)

model_options = sorted(
    df.loc[df["Make"] == make, "Model"].dropna().unique()
)

car_model = st.selectbox("Car Model", model_options)

year = st.selectbox(
    "Manufacturing Year",
    sorted(df["Year"].dropna().unique(), reverse=True)
)

fuel = st.selectbox(
    "Engine Fuel Type",
    sorted(df["Engine Fuel Type"].dropna().unique())
)

hp = st.selectbox(
    "Engine HP",
    sorted(df["Engine HP"].dropna().unique())
)

cylinders = st.selectbox(
    "Engine Cylinders",
    sorted(df["Engine Cylinders"].dropna().unique())
)

transmission = st.selectbox(
    "Transmission Type",
    sorted(df["Transmission Type"].dropna().unique())
)

wheels = st.selectbox(
    "Driven Wheels",
    sorted(df["Driven_Wheels"].dropna().unique())
)

doors = st.selectbox(
    "Number of Doors",
    sorted(df["Number of Doors"].dropna().unique())
)

category = st.selectbox(
    "Market Category",
    sorted(df["Market Category"].dropna().unique())
)

size = st.selectbox(
    "Vehicle Size",
    sorted(df["Vehicle Size"].dropna().unique())
)

style = st.selectbox(
    "Vehicle Style",
    sorted(df["Vehicle Style"].dropna().unique())
)

highway = st.selectbox(
    "Highway MPG",
    sorted(df["highway MPG"].dropna().unique())
)

city = st.selectbox(
    "City MPG",
    sorted(df["city mpg"].dropna().unique())
)

popularity = st.selectbox(
    "Popularity",
    sorted(df["Popularity"].dropna().unique())
)

if st.button("Predict Car Price"):

    car = pd.DataFrame([{
        "Make": make,
        "Model": car_model,
        "Year": year,
        "Engine Fuel Type": fuel,
        "Engine HP": hp,
        "Engine Cylinders": cylinders,
        "Transmission Type": transmission,
        "Driven_Wheels": wheels,
        "Number of Doors": doors,
        "Market Category": category,
        "Vehicle Size": size,
        "Vehicle Style": style,
        "highway MPG": highway,
        "city mpg": city,
        "Popularity": popularity
    }])

    prediction = model.predict(car)

    st.success(
        f"Predicted Car Price: ${prediction[0]:,.2f}"
    )
