import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.set_page_config(page_title="E-Commerce Delivery Delay Predictor", page_icon="🚚", layout="centered")

with open("delay_model.pkl", "rb") as f:
    model = pickle.load(f)

st.markdown("<h1 style='text-align:center; color:#2C3E50;'>🚚 Delivery Delay Prediction App</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#7F8C8D;'>AI-powered prediction for e-commerce logistics</p>", unsafe_allow_html=True)

st.subheader("📦 Package Information")
col1, col2 = st.columns(2)

with col1:
    distance = st.number_input("Distance (km)", min_value=0.0, step=1.0)
    weight = st.number_input("Package Weight (kg)", min_value=0.1, step=0.1)
    cost = st.number_input("Delivery Cost", min_value=0.0, step=1.0)

with col2:
    rating = st.number_input("Delivery Rating (1–5)", min_value=1.0, max_value=5.0, step=0.1)
    delay_hours = st.number_input("Delay Hours (Expected − Actual)", step=0.1)

st.subheader("🌦 Operational Conditions")

col3, col4, col5 = st.columns(3)

with col3:
    weather = st.selectbox("Weather Condition", ["cold","foggy","hot","rainy","stormy"])

with col4:
    partner = st.selectbox("Delivery Partner", ["blue dart","delhivery","dhl","ecom express","ekart","fedex","shadowfax","xpressbees"])

with col5:
    vehicle = st.selectbox("Vehicle Type", ["ev bike","ev van","scooter","truck","van"])

col6, col7 = st.columns(2)

with col6:
    mode = st.selectbox("Delivery Mode", ["same day","standard","two day"])

with col7:
    region = st.selectbox("Region", ["east","north","south","west"])

def preprocess_input():
    cols = list(model.feature_names_in_)
    row = pd.DataFrame(0, index=[0], columns=cols)

    row["distance_km"] = distance
    row["package_weight_kg"] = weight
    row["delivery_cost"] = cost
    row["delivery_rating"] = rating
    row["delay_hours"] = delay_hours

    weather_map = {
        "cold": "weather_condition_cold",
        "foggy": "weather_condition_foggy",
        "hot": "weather_condition_hot",
        "rainy": "weather_condition_rainy",
        "stormy": "weather_condition_stormy",
    }
    if weather in weather_map:
        row[weather_map[weather]] = 1

    partner_map = {
        "blue dart": "delivery_partner_blue dart",
        "delhivery": "delivery_partner_delhivery",
        "dhl": "delivery_partner_dhl",
        "ecom express": "delivery_partner_ecom express",
        "ekart": "delivery_partner_ekart",
        "fedex": "delivery_partner_fedex",
        "shadowfax": "delivery_partner_shadowfax",
        "xpressbees": "delivery_partner_xpressbees",
    }
    if partner in partner_map:
        row[partner_map[partner]] = 1

    vehicle_map = {
        "ev bike": "vehicle_type_ev bike",
        "ev van": "vehicle_type_ev van",
        "scooter": "vehicle_type_scooter",
        "truck": "vehicle_type_truck",
        "van": "vehicle_type_van",
    }
    if vehicle in vehicle_map:
        row[vehicle_map[vehicle]] = 1

    mode_map = {
        "same day": "delivery_mode_same day",
        "standard": "delivery_mode_standard",
        "two day": "delivery_mode_two day",
    }
    if mode in mode_map:
        row[mode_map[mode]] = 1

    region_map = {
        "east": "region_east",
        "north": "region_north",
        "south": "region_south",
        "west": "region_west",
    }
    if region in region_map:
        row[region_map[region]] = 1

    return row

if st.button("🔍 Predict Delay"):
    X = preprocess_input()
    pred = model.predict(X)[0]

    if pred == 1:
        st.error("🔴 Delivery Will Be DELAYED")
    else:
        st.success("🟢 Delivery Will Be ON TIME")
