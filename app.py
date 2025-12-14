import streamlit as st
import requests
import pandas as pd

API_KEY = "f5af4944d96027ccb04d3b102a9fc9ff"   # keep this private later
CITY = "Mumbai"

st.set_page_config(page_title="Weather vs Food Ordering", page_icon="🌧️")
st.title("🌧️ Weather vs Food Ordering Trends")

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()

# ---- WEATHER SECTION ----
st.subheader(f"Current Weather in {CITY}")

if response.status_code == 200 and "main" in data:
    temp = data["main"]["temp"]
    condition = data["weather"][0]["description"]
    rain = data.get("rain", {}).get("1h", 0)

    st.write(f"🌡️ Temperature: **{temp} °C**")
    st.write(f"🌦️ Condition: **{condition}**")
    st.write(f"☔ Rainfall (last 1 hour): **{rain} mm**")

else:
    st.warning("Weather API not ready yet (API key activation may take a few minutes).")
    st.write("API Response:", data)

# ---- FOOD ORDER DATA ----
st.subheader("🍔 Food Ordering Trend")

orders_df = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Orders": [120, 150, 180, 210, 170]
})

st.line_chart(orders_df.set_index("Day"))

# ---- INSIGHT ----
st.subheader("📊 Insight")

if response.status_code == 200 and "main" in data and rain > 0:
    st.success("Rainy weather correlates with increased food ordering ☔🍕")
else:
    st.info("Food ordering remains stable during clear weather 🌤️")
