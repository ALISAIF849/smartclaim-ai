import streamlit as st
import requests

st.set_page_config(layout="wide")

st.title("🚗 SmartClaim AI")

uploaded = st.file_uploader("Upload Vehicle Damage Image")

if uploaded:
    files = {"file": uploaded.getvalue()}
    response = requests.post("http://127.0.0.1:8000/claim/", files=files)

    data = response.json()

    col1, col2, col3 = st.columns(3)

    col1.metric("Damage %", f"{data['damage_percent']}%")
    col2.metric("Estimated Cost", f"₹{data['estimated_cost']}")
    col3.metric("Fraud Score", data['fraud_score'])

    st.image(uploaded)
