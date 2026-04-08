import streamlit as st
import requests

st.set_page_config(
    page_title="PakWheels Price Predictor",
    page_icon="🚗",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #0f1117;
    color: #e8e8e8;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 2rem 4rem 2rem; max-width: 780px; }

/* ── Header banner ── */
.pw-header {
    background: linear-gradient(135deg, #1a1f2e 0%, #141824 100%);
    border: 1px solid #2a3044;
    border-radius: 16px;
    padding: 2rem 2.4rem 1.6rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.pw-header::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(230,74,25,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.pw-header::after {
    content: '';
    position: absolute;
    bottom: -30px; left: 30px;
    width: 120px; height: 120px;
    background: radial-gradient(circle, rgba(255,160,0,0.07) 0%, transparent 70%);
    border-radius: 50%;
}
.pw-badge {
    display: inline-block;
    background: rgba(230,74,25,0.15);
    color: #e64a19;
    border: 1px solid rgba(230,74,25,0.3);
    border-radius: 20px;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 3px 12px;
    margin-bottom: 0.8rem;
}
.pw-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2rem;
    color: #f0f0f0;
    margin: 0 0 0.4rem 0;
    line-height: 1.2;
}
.pw-subtitle {
    color: #7a8299;
    font-size: 0.88rem;
    font-weight: 300;
    margin: 0;
}

/* ── Section labels ── */
.section-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #e64a19;
    margin-bottom: 0.9rem;
    margin-top: 0.2rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(to right, #2a3044, transparent);
}

/* ── Card wrapper ── */
.card {
    background: #141824;
    border: 1px solid #222840;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1.2rem;
}

/* ── Input labels ── */
label[data-testid="stWidgetLabel"] p {
    color: #9ba3bc !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.03em !important;
    text-transform: uppercase !important;
}

/* ── Selectbox & number input ── */
.stSelectbox > div > div,
.stNumberInput > div > div > input {
    background-color: #1c2130 !important;
    border: 1px solid #2a3350 !important;
    border-radius: 8px !important;
    color: #dde1ee !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stSelectbox > div > div:hover,
.stNumberInput > div > div > input:focus {
    border-color: #e64a19 !important;
    box-shadow: 0 0 0 2px rgba(230,74,25,0.12) !important;
}

/* ── Predict button ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #e64a19 0%, #bf360c 100%) !important;
    color: #fff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 0 !important;
    transition: opacity 0.2s, transform 0.15s !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Result cards ── */
.result-high {
    background: linear-gradient(135deg, #1a2a1a, #152015);
    border: 1px solid #2d5a2d;
    border-left: 4px solid #4caf50;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-top: 1.2rem;
}
.result-low {
    background: linear-gradient(135deg, #1e1a14, #1a1610);
    border: 1px solid #4a3a1a;
    border-left: 4px solid #ffa000;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-top: 1.2rem;
}
.result-label {
    font-family: 'DM Serif Display', serif;
    font-size: 1.5rem;
    margin: 0 0 0.3rem 0;
}
.result-high .result-label { color: #81c784; }
.result-low  .result-label { color: #ffb300; }
.result-desc {
    color: #7a8299;
    font-size: 0.82rem;
    margin: 0;
}
.confidence-pill {
    display: inline-block;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 3px 14px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #c0c8dc;
    margin-top: 0.8rem;
}

/* ── Divider ── */
.pw-divider {
    border: none;
    border-top: 1px solid #1e2538;
    margin: 1.4rem 0;
}

/* ── Footer ── */
.pw-footer {
    text-align: center;
    color: #3a4260;
    font-size: 0.75rem;
    margin-top: 2.5rem;
    letter-spacing: 0.04em;
}

/* ── Error box ── */
.stAlert {
    border-radius: 10px !important;
    font-size: 0.85rem !important;
}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="pw-header">
    <div class="pw-badge">AI 620 · Assignment 3</div>
    <h1 class="pw-title">PakWheels Price Predictor</h1>
    <p class="pw-subtitle">Enter car specifications to classify listing as High Price or Low Price using a trained SVM model.</p>
</div>
""", unsafe_allow_html=True)

# ── Vehicle Identity ───────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Vehicle Details</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    year = st.selectbox("Model Year", list(range(2022, 1989, -1)))
with col2:
    engine = st.selectbox("Engine (cc)", [660, 800, 1000, 1300, 1500, 1600, 1800, 2000, 2700, 2800, 3000, 3500])
with col3:
    mileage = st.number_input("Mileage (km)", min_value=1, max_value=400000, value=80000, step=5000)

st.markdown('<hr class="pw-divider">', unsafe_allow_html=True)

# ── Specifications ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Specifications</div>', unsafe_allow_html=True)

col4, col5 = st.columns(2)
with col4:
    transmission = st.selectbox("Transmission", ["Automatic", "Manual"])
    fuel         = st.selectbox("Fuel Type", ["Petrol", "Diesel", "Hybrid"])
with col5:
    body_type = st.selectbox("Body Type", [
        "Sedan", "Hatchback", "SUV", "Crossover",
        "Mini Van", "Double Cabin", "Van",
        "Station Wagon", "Coupe", "Pick Up"
    ])
    city = st.selectbox("Listed City", [
        "Lahore", "Karachi", "Islamabad", "Rawalpindi",
        "Peshawar", "Faisalabad", "Multan", "Gujranwala",
        "Sialkot", "Sargodha", "Hyderabad", "Abbottabad",
        "Bahawalpur", "Quetta", "Mardan"
    ])

st.markdown('<hr class="pw-divider">', unsafe_allow_html=True)

# ── Predict ────────────────────────────────────────────────────────────────────
predict_clicked = st.button("Predict Price Category →", use_container_width=True)

if predict_clicked:
    payload = {
        "year":         year,
        "engine":       engine,
        "mileage":      mileage,
        "transmission": transmission,
        "fuel":         fuel,
        "body_type":    body_type,
        "city":         city,
    }

    try:
        with st.spinner("Running model inference..."):
            response = requests.post("http://localhost:8000/predict", json=payload, timeout=5)
        result = response.json()

        if "error" in result:
            st.error(f"API Error: {result['error']}")
        else:
            label      = result["label"]
            confidence = result["confidence"]
            prediction = result["prediction"]

            if prediction == 1:
                st.markdown(f"""
                <div class="result-high">
                    <p class="result-label">💹 High Price Category</p>
                    <p class="result-desc">This listing is predicted to be priced at or above the market median (≥ PKR 3,000,000).</p>
                    <span class="confidence-pill">Model Confidence: {confidence*100:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-low">
                    <p class="result-label">🏷️ Low Price Category</p>
                    <p class="result-desc">This listing is predicted to be priced below the market median (< PKR 3,000,000).</p>
                    <span class="confidence-pill">Model Confidence: {confidence*100:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to backend. Run `python backend.py` in a terminal first.")
    except Exception as e:
        st.error(f"Unexpected error: {e}")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<p class="pw-footer">AI 620 · Fundamentals of Data Engineering · SBASSE, LUMS</p>
""", unsafe_allow_html=True)