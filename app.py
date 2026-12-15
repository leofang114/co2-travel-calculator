from cities import CITIES
import streamlit as st 

st.title("Train vs Car vs Plane: CO₂ Calculator")
origin = st.selectbox("From", list(CITIES.keys()))
destination = st.selectbox("To", list(CITIES.keys()))
if origin == destination:
    st.warning("Pick two different cities.")
    st.stop()
st.write(f"You picked {origin} → {destination}")