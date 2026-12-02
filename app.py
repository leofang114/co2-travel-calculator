from cities import CITIES
import streamlit as st 

st.title("Train vs Car vs Plane: CO₂ Calculator")
origin = st.selectbox("From", list(CITIES.keys()))
desination = st.selectbox("To", list(CITIES.keys()))
st.write(f"You picked {origin} → {desination}")