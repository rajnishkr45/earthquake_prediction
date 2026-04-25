import streamlit as st
import numpy as np
import joblib

# =========================
# LOAD BEST MODEL
# =========================
model = joblib.load("earthquake_model.pkl")
scaler = joblib.load("scaler.pkl")

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Earthquake Predictor",
    page_icon="🌍",
    layout="wide"
)

# =========================
# CUSTOM CSS (MODERN UI)
# =========================
st.markdown("""
<style>
body {
    background: linear-gradient(to right, #141e30, #243b55);
}
.title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: #000;
}
.subtitle {
    text-align: center;
    color: #dddddd;
    margin-bottom: 30px;
}
.card {
    padding: 25px;
    border-radius: 15px;
    background: #1f2c3a;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
    text-align: center;
}
.stButton>button {
    width: 100%;
    height: 50px;
    font-size: 18px;
    border-radius: 10px;
    background: #ff4b4b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown('<div class="title">🌍 Earthquake Magnitude Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-powered prediction using geological features</div>', unsafe_allow_html=True)

# =========================
# INPUT SECTION
# =========================
st.markdown("### 📊 Enter Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    depth = st.slider("Depth (km)", 0.0, 100.0, 10.0)
    lat = st.number_input("Latitude", value=20.0)

with col2:
    lon = st.number_input("Longitude", value=75.0)
    stress = st.slider("Crustal Stress Index", 0.0, 1.0, 0.5)

with col3:
    himalayan = st.slider("Himalayan Proximity", 0.0, 1.0, 0.5)
    fault = st.slider("Fault Proximity", 0.0, 1.0, 0.5)

# =========================
# PREDICTION
# =========================
st.markdown("")

if st.button("🚀 Predict Earthquake Magnitude"):

    input_data = np.array([[depth, lat, lon, stress, himalayan, fault]])
    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)[0]

    # Result Card
    st.markdown(f"""
    <div class="card">
        <h2 style="color:white;">Predicted Magnitude</h2>
        <h1 style="color:#00ffcc;">{prediction:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📌 Interpretation")

    if prediction < 3:
        st.success("🟢 Low Intensity — Barely noticeable")
    elif prediction < 5:
        st.warning("🟡 Moderate — Noticeable shaking")
    else:
        st.error("🔴 High — Potential damage")

# =========================
# FOOTER
# =========================
st.markdown("---")
st.markdown("💡 Built using Machine Learning (Random Forest) | Clean UI • Fast Prediction")