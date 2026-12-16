import streamlit as st
import pandas as pd
import joblib

# =========================================================
# HEARTCARE - CLIENT & UNIVERSITY SUBMISSION EDITION
# Keep this file in the same folder as heart_model.pkl
# =========================================================

st.set_page_config(
    page_title="HeartCare | Clinical Risk Analytics",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- EXECUTIVE CLINICAL THEME --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg-page: #F8FAFC;
    --bg-surface: #FFFFFF;
    --bg-subtle: #F1F5F9;
    --primary: #0F4C81;        /* Classic Medical Navy */
    --primary-light: #EFF6FF;
    --accent: #0D9488;         /* Clinical Teal */
    --accent-hover: #0F766E;
    --text-main: #0F172A;      /* Deep Slate */
    --text-muted: #475569;
    --text-soft: #64748B;
    --border: #E2E8F0;
    --border-focus: #0D9488;
    --danger-bg: #FEF2F2;
    --danger-border: #DC2626;
    --danger-text: #991B1B;
    --success-bg: #ECFDF5;
    --success-border: #059669;
    --success-text: #065F46;
}

/* Base App Canvas */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background-color: var(--bg-page) !important;
    color: var(--text-main) !important;
    font-family: 'Inter', sans-serif !important;
}

.block-container {
    max-width: 1180px;
    padding: 1.75rem 2.25rem 3.5rem;
}

/* Typography */
h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 {
    color: var(--text-main) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}

p, li, span, .stCaption, [data-testid="stMarkdownContainer"] p {
    color: var(--text-muted) !important;
}

/* Widget Labels */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] {
    color: #1E293B !important;
    font-weight: 600 !important;
    font-size: 0.875rem !important;
}

/* Clean Light Clinical Sidebar (Higher contrast & modern SaaS feel) */
[data-testid="stSidebar"] {
    background-color: var(--bg-surface) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] h1 {
    color: var(--primary) !important;
    font-size: 1.5rem !important;
}
[data-testid="stSidebar"] h3 {
    color: var(--text-main) !important;
    font-size: 0.9rem !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-soft) !important;
}
[data-testid="stSidebar"] p, [data-testid="stSidebar"] li {
    color: var(--text-muted) !important;
    font-size: 0.9rem !important;
}
[data-testid="stSidebar"] hr {
    border-color: var(--border) !important;
    margin: 1.1rem 0 !important;
}

/* Sidebar Badge */
.sidebar-badge {
    display: inline-block;
    background: var(--primary-light);
    color: var(--primary) !important;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    padding: 4px 10px;
    border-radius: 999px;
    border: 1px solid #BFDBFE;
    margin-bottom: 6px;
}

/* Hero Banner */
.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #0F172A 0%, #0F4C81 55%, #0D9488 100%);
    padding: 36px 40px;
    border-radius: 20px;
    box-shadow: 0 14px 32px -8px rgba(15, 76, 129, 0.22);
    margin-bottom: 28px;
}
.hero::after {
    content: "✚";
    position: absolute;
    right: 36px;
    top: -28px;
    font-size: 170px;
    line-height: 1;
    color: rgba(255, 255, 255, 0.06);
    pointer-events: none;
}
.hero .eyebrow {
    display: inline-block;
    background: rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(6px);
    color: #CCFBF1 !important;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    font-size: 11px;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 999px;
    border: 1px solid rgba(255, 255, 255, 0.18);
}
.hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(26px, 3.6vw, 38px) !important;
    line-height: 1.2;
    margin: 14px 0 8px !important;
}
.hero p {
    color: #E2E8F0 !important;
    font-size: 15px;
    line-height: 1.55;
    margin: 0;
    max-width: 660px;
}

/* Section Headers */
.section-heading {
    color: var(--text-main) !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    margin: 4px 0 2px;
}
.section-help {
    color: var(--text-soft) !important;
    font-size: 0.875rem;
    margin-bottom: 16px;
}

/* Form Container */
div[data-testid="stForm"] {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 18px !important;
    padding: 26px 28px 24px !important;
    box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.04) !important;
}

/* Inputs & Selectboxes */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: var(--bg-page) !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    transition: all 0.15s ease;
}
div[data-baseweb="input"] > div:focus-within,
div[data-baseweb="select"] > div:focus-within {
    background-color: #FFFFFF !important;
    border-color: var(--border-focus) !important;
    box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.15) !important;
}
div[data-baseweb="input"] input,
div[data-baseweb="select"] input,
div[data-baseweb="select"] span,
div[data-baseweb="select"] div {
    color: var(--text-main) !important;
    -webkit-text-fill-color: var(--text-main) !important;
    font-weight: 500 !important;
}
/* Number input +/- step buttons */
div[data-testid="stNumberInput"] button {
    background-color: var(--bg-subtle) !important;
    color: var(--text-main) !important;
    border-left: 1px solid #CBD5E1 !important;
}
div[data-testid="stNumberInput"] button:hover {
    background-color: #E2E8F0 !important;
}

/* Dropdown Menus */
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"] {
    background-color: #FFFFFF !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.1) !important;
}
[role="option"] {
    color: var(--text-main) !important;
    background-color: #FFFFFF !important;
}
[role="option"]:hover, [aria-selected="true"] {
    background-color: var(--primary-light) !important;
    color: var(--primary) !important;
}

/* Primary Submit Button */
div[data-testid="stFormSubmitButton"] > button,
.stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 50px;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.98rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.01em;
    box-shadow: 0 8px 18px -4px rgba(13, 148, 136, 0.32) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}
div[data-testid="stFormSubmitButton"] > button p,
.stButton > button p {
    color: #FFFFFF !important;
}
div[data-testid="stFormSubmitButton"] > button:hover,
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 12px 22px -4px rgba(13, 148, 136, 0.42) !important;
}

/* KPI Metric Cards */
.metric-card {
    background: var(--bg-surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 16px 20px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}
.metric-label {
    color: var(--text-soft) !important;
    font-size: 11px;
    letter-spacing: 0.08em;
    font-weight: 700;
    text-transform: uppercase;
}
.metric-value {
    color: var(--text-main) !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 22px;
    font-weight: 800;
    margin-top: 4px;
}

/* Result Cards (Semantic Clinical Colors) */
.result-card {
    border-radius: 16px;
    padding: 24px 28px;
    margin: 14px 0 20px;
    box-shadow: 0 6px 20px -4px rgba(15, 23, 42, 0.06);
}
.result-positive {
    background: var(--danger-bg);
    border: 1px solid #FECACA;
    border-left: 6px solid var(--danger-border);
}
.result-negative {
    background: var(--success-bg);
    border: 1px solid #A7F3D0;
    border-left: 6px solid var(--success-border);
}
.result-kicker {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}
.result-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 24px;
    font-weight: 800;
    margin: 6px 0 4px;
}
.result-copy {
    font-size: 14.5px;
    margin: 0;
}

/* Alerts & Dataframes */
div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: 1px solid var(--border) !important;
}
div[data-testid="stAlert"] p {
    color: var(--text-main) !important;
}

/* Footer */
.footer {
    text-align: center;
    color: var(--text-soft) !important;
    font-size: 12px;
    letter-spacing: 0.4px;
    padding-top: 32px;
    margin-top: 24px;
    border-top: 1px solid var(--border);
}

hr {
    border-color: var(--border) !important;
    margin: 1.25rem 0 !important;
}

@media (max-width: 700px) {
    .block-container { padding: 1rem 1rem 2rem; }
    .hero { padding: 24px 20px; border-radius: 16px; }
    div[data-testid="stForm"] { padding: 18px 16px !important; }
}
</style>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown('<div class="sidebar-badge">CLINICAL ML SUITE</div>', unsafe_allow_html=True)
    st.markdown("# 🫀 HeartCare")
    st.markdown("Cardiovascular Risk Screening & Predictive Analytics")
    st.markdown("---")
    st.markdown("### Workflow")
    st.markdown("1. **Patient Profile** — Demographics & symptoms")
    st.markdown("2. **Clinical Vitals** — BP, cholesterol & heart rate")
    st.markdown("3. **Diagnostic Tests** — ECG, ST slope & fluoroscopy")
    st.markdown("4. **Model Inference** — Risk class & probability")
    st.markdown("---")
    st.markdown("### Project Scope")
    st.write(
        "Designed to demonstrate end-to-end supervised classification on "
        "structured clinical biomarkers using a serialized Scikit-Learn pipeline."
    )
    st.markdown("---")
    st.caption("Academic & Client Prototype • Not for Clinical Diagnosis")

# -------------------- LOAD MODEL --------------------
@st.cache_resource
def load_model():
    return joblib.load("heart_model.pkl")

st.markdown("""
<div class="hero">
    <div class="eyebrow">PREDICTIVE HEALTH ANALYTICS &nbsp;•&nbsp; ML DECISION SUPPORT</div>
    <h1>Heart Disease Risk Assessment</h1>
    <p>Enter standardized patient vitals and diagnostic test results below to generate an instant classification and probability breakdown from the trained machine learning model.</p>
</div>
""", unsafe_allow_html=True)

try:
    model = load_model()
except FileNotFoundError:
    st.error("`heart_model.pkl` not found. Please place the model file in the same directory as `heart_disease_app_client.py`.")
    st.stop()
except Exception as error:
    st.error(f"Failed to load model: {error}")
    st.exception(error)
    st.stop()

st.markdown('<div class="section-heading">Patient Clinical Intake</div>', unsafe_allow_html=True)
st.markdown('<div class="section-help">Ensure all encoded values and category labels match the preprocessing schema used during model training.</div>', unsafe_allow_html=True)

# -------------------- INPUT FORM --------------------
with st.form("heartcare_patient_form"):
    st.markdown("#### 1. Demographic & Symptom Profile")
    a, b, c = st.columns(3)
    with a:
        age = st.number_input("Age (years)", min_value=1, max_value=120, value=45)
    with b:
        sex = st.selectbox("Sex (encoded: 0 / 1)", [0, 1], help="0 = Female, 1 = Male (verify against your training dataset encoding).")
    with c:
        chest_pain_type = st.selectbox("Chest Pain Type (1–4)", [1, 2, 3, 4], help="1: Typical Angina, 2: Atypical Angina, 3: Non-anginal Pain, 4: Asymptomatic")

    st.markdown("---")
    st.markdown("#### 2. Baseline Clinical Measurements")
    a, b, c = st.columns(3)
    with a:
        resting_blood_pressure = st.number_input("Resting Blood Pressure (mm Hg)", min_value=0, max_value=300, value=120)
    with b:
        serum_cholesterol = st.number_input("Serum Cholesterol (mg/dl)", min_value=0, max_value=700, value=200)
    with c:
        max_heart_rate = st.number_input("Max Heart Rate Achieved (bpm)", min_value=0, max_value=300, value=150)

    st.markdown("---")
    st.markdown("#### 3. Diagnostic & Stress Test Results")
    a, b, c = st.columns(3)
    with a:
        fasting_blood_sugar = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1], help="0 = False (≤ 120 mg/dl), 1 = True (> 120 mg/dl)")
    with b:
        resting_ekg = st.selectbox("Resting ECG Results (0–2)", [0, 1, 2], help="0: Normal, 1: ST-T Wave Abnormality, 2: Left Ventricular Hypertrophy")
    with c:
        exercise_angina = st.selectbox("Exercise-Induced Angina", [0, 1], help="0 = No, 1 = Yes")

    a, b, c = st.columns(3)
    with a:
        oldpeak = st.number_input("Oldpeak (ST Depression)", min_value=0.0, max_value=10.0, value=1.0, step=0.1)
    with b:
        slope = st.selectbox("Peak Exercise ST Slope (1–3)", [1, 2, 3], help="1: Upsloping, 2: Flat, 3: Downsloping")
    with c:
        major_vessels = st.selectbox("Major Vessels Colored (0–3)", [0, 1, 2, 3])

    thal = st.selectbox(
        "Thalassemia (Thal)",
        ["normal", "fixed defect", "reversible defect"],
        help="Category strings must match the exact labels in your training dataset."
    )

    st.markdown("")
    submitted = st.form_submit_button("Run Risk Assessment", use_container_width=True)

# -------------------- PREDICTION RESULT --------------------
if submitted:
    input_data = pd.DataFrame([{
        "slope_of_peak_exercise_st_segment": slope,
        "thal": thal,
        "resting_blood_pressure": resting_blood_pressure,
        "chest_pain_type": chest_pain_type,
        "num_major_vessels": major_vessels,
        "fasting_blood_sugar_gt_120_mg_per_dl": fasting_blood_sugar,
        "resting_ekg_results": resting_ekg,
        "serum_cholesterol_mg_per_dl": serum_cholesterol,
        "oldpeak_eq_st_depression": oldpeak,
        "sex": sex,
        "age": age,
        "max_heart_rate_achieved": max_heart_rate,
        "exercise_induced_angina": exercise_angina
    }])

    try:
        prediction = model.predict(input_data)[0]
        pred_class = int(prediction)

        probabilities = model.predict_proba(input_data)[0] if hasattr(model, "predict_proba") else None
        confidence_str = f"{max(probabilities):.1%}" if probabilities is not None else "N/A"

        st.markdown("---")
        st.markdown('<div class="section-heading">Diagnostic Model Output</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-help">Real-time inference summary generated from the submitted patient parameters.</div>', unsafe_allow_html=True)

        # Top KPI Summary Strip
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Predicted Class</div>
                <div class="metric-value">Class {pred_class}</div>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Model Confidence</div>
                <div class="metric-value">{confidence_str}</div>
            </div>
            """, unsafe_allow_html=True)
        with m3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Resting BP</div>
                <div class="metric-value">{resting_blood_pressure} mm Hg</div>
            </div>
            """, unsafe_allow_html=True)
        with m4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Max Heart Rate</div>
                <div class="metric-value">{max_heart_rate} bpm</div>
            </div>
            """, unsafe_allow_html=True)

        # Primary Diagnosis Banner
        if pred_class == 1:
            st.markdown("""
            <div class="result-card result-positive">
                <div class="result-kicker" style="color:#DC2626 !important;">HIGH RISK INDICATOR • CLASS 1</div>
                <div class="result-title" style="color:#991B1B !important;">Elevated Heart Disease Risk Detected</div>
                <p class="result-copy" style="color:#7F1D1D !important;">The model classified the submitted biomarkers into Class 1 (presence of heart disease indicators).</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-card result-negative">
                <div class="result-kicker" style="color:#059669 !important;">LOW RISK INDICATOR • CLASS 0</div>
                <div class="result-title" style="color:#065F46 !important;">No Heart Disease Predicted</div>
                <p class="result-copy" style="color:#064E3B !important;">The model classified the submitted biomarkers into Class 0 (absence of heart disease indicators).</p>
            </div>
            """, unsafe_allow_html=True)

        # Probability Breakdown
        if probabilities is not None:
            classes = getattr(model, "classes_", list(range(len(probabilities))))
            probability_df = pd.DataFrame({
                "Class": [f"Class {c}" for c in classes],
                "Probability": probabilities
            })
            col_chart, col_table = st.columns([1.4, 1])
            with col_chart:
                st.markdown("#### Class Probability Distribution")
                st.bar_chart(probability_df.set_index("Class"), color="#0D9488")
            with col_table:
                st.markdown("#### Confidence Breakdown")
                display_df = probability_df.copy()
                display_df["Probability"] = display_df["Probability"].map(lambda v: f"{v:.2%}")
                st.dataframe(display_df, hide_index=True, use_container_width=True)

        st.info(
            "**Disclaimer:** This application is an academic and technical demonstration. "
            "Predictions are generated statistically and must not replace professional clinical judgment."
        )
    except Exception as error:
        st.error("Prediction failed due to a schema mismatch between the model pipeline and input data.")
        st.code(str(error))
        st.info(
            "Verify that `heart_model.pkl` includes the full preprocessing pipeline and that "
            "column names and `thal` categories match your training notebook."
        )

st.markdown(
    '<div class="footer">HEARTCARE ANALYTICS SUITE &nbsp;•&nbsp; MACHINE LEARNING DEMONSTRATION<br>FOR EDUCATIONAL & EVALUATION PURPOSES ONLY</div>',
    unsafe_allow_html=True
)
