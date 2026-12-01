import streamlit as st 

st.title("Train vs Car vs Plane: CO₂ Calculator")
origin = st.selectbox("From", ["London", "Edinburgh", "Manchester"])
desination = st.selectbox("To", ["London", "Edinburgh", "Manchester"])
st.write(f"You picked {origin} → {desination}")