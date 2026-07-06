import streamlit as st
from weather import get_coordinates, get_weather

st.set_page_config(
    page_title="Weather Predictor",
    page_icon="🌦️",
    layout="centered"
)

st.title("🌦️ Weather Predictor")

city = st.text_input(
    "Enter City Name",
    placeholder="Example: Chennai,France"
)

if st.button("Get Weather"):

    coordinates = get_coordinates(city)

    if coordinates:

        latitude, longitude = coordinates

        weather = get_weather(latitude, longitude)

        st.success(f"Weather for {city.title()}")

        st.metric(
            "🌡️ Temperature",
            f"{weather['temperature_2m']} °C"
        )

        st.metric(
            "💧 Humidity",
            f"{weather['relative_humidity_2m']} %"
        )

        st.metric(
            "🌬️ Wind Speed",
            f"{weather['wind_speed_10m']} km/h"
        )

    else:

        st.error("❌ City not found. Please enter a valid city.")