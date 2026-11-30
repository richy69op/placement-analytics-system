import os
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import mysql.connector

st.set_page_config(page_title="Placement Analytics System", layout="wide")

INK_NAVY = "#12213D"
NAVY_DEEP = "#0D1A30"
BRASS = "#C9A24C"
RUST = "#A14B3B"
PARCHMENT = "#EDE3CF"
SLATE = "#5C6B85"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

h1, h2, h3 {{
    font-family: 'Fraunces', serif !important;
    letter-spacing: -0.01em;
}}

.letterhead {{ margin-bottom: 1.75rem; }}
.eyebrow {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.18em;
    color: {BRASS};
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}}
.letterhead h1 {{
    font-size: 2.1rem;
    color: {PARCHMENT};
    margin: 0 0 0.6rem 0;
}}
.letterhead .rule {{
    border: none;
    border-top: 2px solid {BRASS};
    border-bottom: 1px solid {SLATE};
    height: 4px;
    margin: 0 0 0.85rem 0;
}}
.letterhead .subtitle {{
    color: {SLATE};
    font-size: 0.95rem;
    margin: 0;
}}

.section-eyebrow {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.16em;
    color: {SLATE};
    text-transform: uppercase;
    margin-bottom: 0.15rem;
}}

[data-testid="stSidebar"] {{
    background-color: {NAVY_DEEP};
    border-right: 1px solid {SLATE}33;
}}
[data-testid="stSidebar"] h2 {{
    font-family: 'Fraunces', serif !important;
    color: {PARCHMENT};
}}
[data-testid="stWidgetLabel"] p {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.06em;
    color: {SLATE};
    text-transform: uppercase;
}}

.stButton > button {{
    font-family: 'IBM Plex Mono', monospace;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    font-size: 0.78rem;
    font-weight: 600;
    border: 1px solid {BRASS};
    border-radius: 4px;
    transition: transform 0.12s ease;
}}
.stButton > button:hover {{
    transform: translateY(-1px);
    border-color: {BRASS};
}}

[data-baseweb="tab-list"] {{
    gap: 1.5rem;
    border-bottom: 1px solid {SLATE}55;
}}
[data-baseweb="tab"] {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: {SLATE};
}}
[data-baseweb="tab"][aria-selected="true"] {{
    color: {BRASS} !important;
}}
[data-baseweb="tab-highlight"] {{
    background-color: {BRASS} !important;
}}

.stamp-wrap {{
    display: flex;
    justify-content: center;
    padding: 1.5rem 0 0.5rem 0;
}}
.stamp {{
    width: 190px;
    height: 190px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    transform: rotate(-6deg);
    border: 3px double currentColor;
    text-align: center;
}}
.stamp-word {{
    font-family: 'Fraunces', serif;
    font-weight: 700;
    font-size: 1.5rem;
    letter-spacing: 0.03em;
    line-height: 1.1;
}}
.stamp-sub {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.08em;
    margin-top: 0.4rem;
    opacity: 0.85;
}}
.stamp--yes {{ color: {BRASS}; }}
.stamp--no  {{ color: {RUST}; }}
</style>
""", unsafe_allow_html=True)

plt.rcParams.update({
    "figure.facecolor": "none",
    "axes.facecolor": "none",
    "savefig.facecolor": "none",
    "text.color": PARCHMENT,
    "axes.labelcolor": PARCHMENT,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "axes.edgecolor": SLATE,
    "font.family": "monospace",
    "font.size": 9,
})

st.markdown(f"""
<div class="letterhead">
    <div class="eyebrow">Campus Recruitment | Analytics Office</div>
    <h1>Placement Analytics System</h1>
    <div class="rule"></div>
    <p class="subtitle">Estimate placement odds from academic and skill records, and compare against institutional history.</p>
</div>
""", unsafe_allow_html=True)


@st.cache_resource
def load_artifacts():
    model = joblib.load("placement_model.pkl")
    encoders = joblib.load("encoders.pkl")
    feature_cols = joblib.load("feature_cols.pkl")
    return model, encoders, feature_cols


model, encoders, feature_cols = load_artifacts()


@st.cache_data
def load_historical_data():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "placement_db")
        )
        df = pd.read_sql("SELECT * FROM student_records;", conn)
        conn.close()
        return df
    except Exception:
        if os.path.exists("college_student_placement_dataset.csv"):
            df = pd.read_csv("college_student_placement_dataset.csv")
            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
                .str.replace("-", "_")
            )
            return df
        raise


try:
    history_df = load_historical_data()
    db_connected = True
except Exception as e:
    db_connected = False
    st.warning(f"Could not connect to database for historical charts: {e}")

st.markdown('<div class="section-eyebrow">Applicant Details</div>', unsafe_allow_html=True)
st.subheader("Student Profile")

with st.container(border=True):
    row1 = st.columns(4)
    with row1[0]:
        iq_input = st.slider("IQ", 60, 160, 115, help="IQ score (Dataset range: 41 - 158; key placement threshold: > 110)")
    with row1[1]:
        prev_sem_input = st.slider("Previous Semester Result (GPA)", 0.0, 10.0, 8.2, 0.1)
    with row1[2]:
        cgpa_input = st.slider("CGPA", 0.0, 10.0, 8.4, 0.1, help="Cumulative GPA (key placement threshold: > 8.0)")
    with row1[3]:
        academic_perf_input = st.slider("Academic Performance (1-10)", 1, 10, 8, help="Academic Performance rating on 1-10 scale")

    row2 = st.columns(4)
    with row2[0]:
        internship_options = list(encoders["internship_experience"].classes_)
        default_intern_idx = internship_options.index("Yes") if "Yes" in internship_options else 0
        internship_input = st.selectbox("Internship Experience", internship_options, index=default_intern_idx)
    with row2[1]:
        extra_curricular_input = st.slider("Extra-Curricular Score (0-10)", 0, 10, 7, help="Extra-curricular rating on 0-10 scale")
    with row2[2]:
        communication_input = st.slider("Communication Skills (1-10)", 1, 10, 8, help="Communication rating on 1-10 scale (key placement threshold: >= 8)")
    with row2[3]:
        projects_input = st.number_input("Projects Completed", min_value=0, max_value=10, value=3, help="Number of completed projects (key placement threshold: >= 2)")

    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
    predict_btn = st.button("Predict Placement", use_container_width=True)

st.markdown('<div class="section-eyebrow" style="margin-top:2rem;">Result</div>', unsafe_allow_html=True)
st.subheader("Prediction")

with st.container(border=True):
    if predict_btn:
        internship_encoded = encoders["internship_experience"].transform([internship_input])[0]

        input_dict = {
            "iq": iq_input,
            "prev_sem_result": prev_sem_input,
            "cgpa": cgpa_input,
            "academic_performance": academic_perf_input,
            "internship_experience_encoded": internship_encoded,
            "extra_curricular_score": extra_curricular_input,
            "communication_skills": communication_input,
            "projects_completed": projects_input,
        }
        input_df = pd.DataFrame([input_dict])[feature_cols]

        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0]

        if "placement" in encoders:
            label = encoders["placement"].inverse_transform([prediction])[0]
        else:
            label = prediction

        is_positive = str(label).lower() in ("yes", "1", "placed")
        stamp_class = "stamp--yes" if is_positive else "stamp--no"
        stamp_text = "PLACED" if is_positive else "NOT PLACED"
        confidence = max(probability) * 100
        placement_chance = probability[1] * 100

        result_col1, result_col2 = st.columns([1, 1.4])

        with result_col1:
            st.markdown(f"""
            <div class="stamp-wrap">
                <div class="stamp {stamp_class}">
                    <span class="stamp-word">{stamp_text}</span>
                    <span class="stamp-sub">CONFIDENCE {confidence:.1f}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.write(f"**Placement Probability:** {placement_chance:.1f}%")
            st.progress(float(probability[1]))

            st.markdown("<div style='margin-top: 1rem; font-size: 0.82rem;'>", unsafe_allow_html=True)
            st.markdown("**Placement Criteria Checklist:**")
            st.write(f"- [{'Met' if cgpa_input > 8.0 else 'Low'}] **CGPA**: {cgpa_input:.1f} (Target: > 8.0)")
            st.write(f"- [{'Met' if iq_input > 110 else 'Low'}] **IQ**: {iq_input} (Target: > 110)")
            st.write(f"- [{'Met' if communication_input >= 8 else 'Low'}] **Communication**: {communication_input}/10 (Target: >= 8)")
            st.write(f"- [{'Met' if projects_input >= 2 else 'Low'}] **Projects**: {projects_input} (Target: >= 2)")
            st.markdown("</div>", unsafe_allow_html=True)

        with result_col2:
            st.markdown('<div class="section-eyebrow">Contributing Factors</div>', unsafe_allow_html=True)
            fig, ax = plt.subplots(figsize=(5.5, 3.4))
            importance = model.feature_importances_
            order = np.argsort(importance)
            ax.barh(np.array(feature_cols)[order], importance[order], color=BRASS)
            ax.set_xlabel("Importance")
            for spine in ["top", "right"]:
                ax.spines[spine].set_visible(False)
            st.pyplot(fig)
    else:
        st.markdown(
            f'<p style="color:{SLATE}; padding: 2rem 0; text-align:center;">'
            'Fill in the applicant details above, then click '
            '<b>Predict Placement</b>.</p>',
            unsafe_allow_html=True
        )

st.markdown('<div class="section-eyebrow" style="margin-top:2rem;">Records</div>', unsafe_allow_html=True)
st.subheader("Institutional Trends")

with st.container(border=True):
    if db_connected:
        tab1, tab2, tab3 = st.tabs(["CGPA vs Placement", "IQ Distribution", "Placement Rate"])

        with tab1:
            fig, ax = plt.subplots(figsize=(7, 3.8))
            grouped = [
                history_df.loc[history_df["placement"] == cat, "cgpa"].dropna()
                for cat in history_df["placement"].unique()
            ]
            bp = ax.boxplot(
                grouped,
                tick_labels=history_df["placement"].unique(),
                patch_artist=True,
                medianprops=dict(color=INK_NAVY, linewidth=1.5),
            )
            colors = [BRASS if str(c).lower() == "yes" else RUST for c in history_df["placement"].unique()]
            for patch, color in zip(bp["boxes"], colors):
                patch.set_facecolor(color)
                patch.set_alpha(0.85)
            ax.set_ylabel("CGPA")
            for spine in ["top", "right"]:
                ax.spines[spine].set_visible(False)
            st.pyplot(fig)

        with tab2:
            fig, ax = plt.subplots(figsize=(7, 3.8))
            ax.hist(history_df["iq"], bins=15, color=BRASS, edgecolor=INK_NAVY, alpha=0.9)
            ax.set_xlabel("IQ")
            ax.set_ylabel("Number of Students")
            for spine in ["top", "right"]:
                ax.spines[spine].set_visible(False)
            st.pyplot(fig)

        with tab3:
            placed_counts = history_df["placement"].value_counts()
            colors = [BRASS if str(c).lower() == "yes" else RUST for c in placed_counts.index]
            fig, ax = plt.subplots(figsize=(5, 5))
            wedges, texts, autotexts = ax.pie(
                placed_counts,
                labels=placed_counts.index,
                autopct="%1.1f%%",
                colors=colors,
                wedgeprops=dict(edgecolor=INK_NAVY, linewidth=1.5),
                textprops=dict(color=PARCHMENT),
            )
            st.pyplot(fig)
    else:
        st.markdown(
            f'<p style="color:{SLATE};">Historical charts unavailable - check your database connection.</p>',
            unsafe_allow_html=True
        )