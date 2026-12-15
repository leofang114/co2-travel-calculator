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

# Bar chart comparing the three modes
st.bar_chart(results, x_label="Mode", y_label="kg CO₂e per person")

# Headline: how much the train saves compared with the worst option
train_kg = results["Train"]
worst_mode = max(results, key=results.get)
saving = results[worst_mode] - train_kg
st.success(
    f"Taking the train instead of the {worst_mode.lower()} saves about "
    f"**{saving:.1f} kg CO₂e** ({saving / results[worst_mode]:.0%} less)."
)

# Explain the method so users (and interviewers) can see the assumptions
with st.expander("How is this calculated?"):
    st.markdown(
        """
- **Distance:** straight-line distance between the cities (haversine formula),
  then +20% for train and car to allow for real routes. Flights use the straight
  line, because the government flight factor already includes an 8% uplift.
- **Emissions:** UK Government GHG Conversion Factors 2026 (DESNZ), in kg CO₂e per km.
  The car figure assumes one person in an average car. The plane figure includes
  radiative forcing (the extra warming effect of emissions at high altitude).
"""
    )