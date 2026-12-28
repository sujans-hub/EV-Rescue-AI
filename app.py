
import streamlit as st

st.title("EV RESCUE AI")
st.subheader("Intelligent EV Emergency Assistance")

battery = st.slider("Battery Percentage", 0, 100, 50)

temperature = st.number_input(
    "Battery Temperature (°C)", value=30
)

voltage = st.number_input(
    "Battery Voltage", value=300
)

st.subheader("Battery Status")

if battery <= 20:
    st.warning("Low Battery! Find charging support.")
else:
    st.success("Battery Level Normal")

st.subheader("Fault Detection")

if temperature > 45 or voltage < 250:
    st.error("Possible Battery Fault Detected")
else:
    st.success("No Abnormal Reading Detected")

st.subheader("Emergency Assistance")

if battery <= 10:
    st.error("Stop safely and contact roadside assistance.")
elif battery <= 20:
    st.warning("Search for a nearby charging station.")
else:
    st.info("Battery level is sufficient.")
