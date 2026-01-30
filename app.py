import streamlit as st
import pandas as pd
from ranker import rank_resumes
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Resume Screening Engine", layout="wide")

# ---------- THEME ----------
st.markdown("""
    <style>
    .block-container {padding-top: 1rem;}
    h1, h2, h3 {color:#2c3e50;}
    </style>
""", unsafe_allow_html=True)


# ---------- GAUGE FUNCTION ----------
def donut_gauge(score):
    fig, ax = plt.subplots(figsize=(2.2, 2.2))
    ax.pie(
        [score, 100-score],
        colors=["#2ecc71", "#ecf0f1"],
        startangle=90,
        wedgeprops={'width': 0.30}
    )
    ax.text(0, 0, f"{score:.1f}%",
            ha='center', va='center',
            fontsize=12, fontweight='bold')
    ax.axis('equal')
    st.pyplot(fig, use_container_width=False)


# ---------- HEADER ----------
st.title("🧠 AI Resume Screening & Candidate Ranking Engine")
st.write("AI-powered ATS system that ranks candidates using NLP similarity with job description.")

# ---------- INPUT ----------
jd = st.text_area("📄 Enter Job Description")
uploaded = st.file_uploader("Upload resumes.csv", type=["csv"])

# ---------- PROCESS ----------
if uploaded and jd:
    df = rank_resumes(jd, uploaded)

    # ---------- PORTFOLIO OVERVIEW ----------
    st.markdown("## 📊 Portfolio Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Candidates", len(df))
    c2.metric("Top Match Score", f"{df['Match_Score'].max():.1f}%")
    c3.metric("Average Match", f"{df['Match_Score'].mean():.1f}%")
    c4.metric("Recommended", len(df[df["Match_Score"] > 50]))

    st.markdown("---")

    # ---------- TABLE ----------
    st.markdown("## 🏆 Candidate Ranking")
    st.dataframe(df, use_container_width=True)

    st.markdown("---")

    # ---------- CANDIDATE REPORT ----------
    st.markdown("## 👤 Candidate Report")
    candidate = st.selectbox("Select Candidate", df["Name"])

    row = df[df["Name"] == candidate].iloc[0]
    selected_score = row["Match_Score"]

    if selected_score > 60:
        st.success(f"✅ STRONG MATCH — Score: {selected_score:.1f}%")
    elif selected_score > 30:
        st.warning(f"⚠️ MODERATE MATCH — Score: {selected_score:.1f}%")
    else:
        st.error(f"❌ WEAK MATCH — Score: {selected_score:.1f}%")

    st.markdown("---")

    # ---------- VISUAL INSIGHTS ----------
    st.markdown("## 📈 Visual Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Match Score Gauge")
        donut_gauge(selected_score)

    with col2:
        st.markdown("#### Match Score Distribution")
        fig, ax = plt.subplots(figsize=(3.5,2.2))
        ax.bar(df["Name"], df["Match_Score"])
        ax.set_ylabel("Score")
        plt.xticks(rotation=30)
        st.pyplot(fig, use_container_width=False)

    st.markdown("---")

    # ---------- SKILL OVERLAP ----------
    st.markdown("## 🧩 Skill Overlap Visualization")

    words = jd.lower().split()
    overlap = []

    for resume in df['Resume_Text']:
        count = sum(word in resume.lower() for word in words)
        overlap.append(count)

    fig2, ax2 = plt.subplots(figsize=(3.5,2.2))
    ax2.bar(df["Name"], overlap)
    ax2.set_ylabel("Overlap")
    plt.xticks(rotation=30)

    st.pyplot(fig2, use_container_width=False)
