import streamlit as st

from cities import CITIES
from distance import haversine_km
from emissions import EMISSION_FACTORS, co2_kg, travel_distance_km

st.title("Train vs Car vs Plane: CO₂ Calculator")
st.caption("Compare the carbon footprint of one person travelling between UK cities.")

city_names = list(CITIES.keys())
origin = st.selectbox("From", city_names, index=city_names.index("London"))
destination = st.selectbox("To", city_names, index=city_names.index("Edinburgh"))

if origin == destination:
    st.warning("Pick two different cities.")
    st.stop()

# Work out the distance, then the CO2 for every mode
straight_km = haversine_km(CITIES[origin], CITIES[destination])
results = {mode: co2_kg(straight_km, mode) for mode in EMISSION_FACTORS}

st.subheader(f"{origin} → {destination}")
st.write(f"Straight-line distance: **{straight_km:.0f} km**")

# One number tile per mode, side by side
columns = st.columns(len(results))
for column, (mode, kg) in zip(columns, results.items()):
    column.metric(
        label=mode,
        value=f"{kg:.1f} kg CO₂e",
        help=f"≈ {travel_distance_km(straight_km, mode):.0f} km travelled",
    )