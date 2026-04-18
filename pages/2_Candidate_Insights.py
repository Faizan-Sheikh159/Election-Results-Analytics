import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Candidate Insights",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

@st.cache_data
def load_data():
    return pd.read_csv(Path("data") / "cleaned_lok_sabha_2019.csv")

df = load_data()
winners = df[df["winner"] == 1].copy()

st.markdown("""
<style>
[data-testid="stSidebar"] {display:none;}
[data-testid="collapsedControl"] {display:none;}
header {visibility:hidden;}
footer {visibility:hidden;}
#MainMenu {visibility:hidden;}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(255, 153, 51, 0.12), transparent 24%),
        radial-gradient(circle at bottom right, rgba(33, 64, 154, 0.18), transparent 24%),
        linear-gradient(135deg, #060816 0%, #090b1c 35%, #0a0d22 100%);
    color: white;
}

.block-container {
    max-width: 100%;
    padding-top: 1.3rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
}

.title {
    font-size: 44px;
    font-weight: 800;
    color: white;
    margin-bottom: 8px;
}

.subtitle {
    font-size: 18px;
    color: #aab4d3;
    margin-bottom: 22px;
}

.panel {
    background: linear-gradient(180deg, rgba(18,22,42,0.90) 0%, rgba(11,14,30,0.90) 100%);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 24px;
    padding: 22px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.22);
    margin-bottom: 22px;
}

.metric-card {
    background: linear-gradient(180deg, rgba(17,22,48,0.95) 0%, rgba(13,17,38,0.95) 100%);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 20px;
    margin-bottom: 18px;
}

.metric-label {
    font-size: 16px;
    color: #cbd5f1;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: white;
    margin-top: 8px;
}

.panel-title {
    font-size: 24px;
    font-weight: 800;
    color: white;
    margin-bottom: 6px;
}

.panel-text {
    font-size: 15px;
    color: #bfc9e4;
    margin-bottom: 18px;
}

div[data-baseweb="select"] > div {
    background: rgba(16,20,36,0.95) !important;
    border: 1px solid rgba(255,255,255,0.10) !important;
    border-radius: 14px !important;
    color: white !important;
}

.stSelectbox label {
    color: #d9e2ff !important;
    font-weight: 600 !important;
}

div.stButton > button {
    width: 100%;
    height: 50px;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.12);
    background: linear-gradient(90deg, rgba(22,26,52,0.92) 0%, rgba(16,19,40,0.92) 100%);
    color: white;
    font-size: 16px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">👤 Candidate Insights</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Analyze candidate demographics, education, age distribution, and top vote-getters.</div>', unsafe_allow_html=True)

view_mode = st.selectbox("View", ["All Candidates", "Winners Only"])
plot_df = winners.copy() if view_mode == "Winners Only" else df.copy()

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="metric-card"><div class="metric-label">Candidates</div><div class="metric-value">{}</div></div>'.format(len(plot_df)), unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-label">Average Age</div><div class="metric-value">{:.1f}</div></div>'.format(plot_df["age"].mean()), unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><div class="metric-label">Female Candidates</div><div class="metric-value">{}</div></div>'.format((plot_df["gender"].astype(str).str.upper() == "FEMALE").sum()), unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="panel"><div class="panel-title">Gender Distribution</div><div class="panel-text">Candidate representation by gender.</div>', unsafe_allow_html=True)
    gender_df = plot_df["gender"].astype(str).str.title().value_counts().reset_index()
    gender_df.columns = ["gender", "count"]
    fig1 = px.pie(gender_df, names="gender", values="count", hole=0.55, color_discrete_sequence=px.colors.sequential.Blues_r)
    fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="panel"><div class="panel-title">Education Categories</div><div class="panel-text">Most common education groups in the selected view.</div>', unsafe_allow_html=True)
    edu_df = plot_df["education"].value_counts().reset_index().head(10)
    edu_df.columns = ["education", "count"]
    fig2 = px.bar(edu_df, x="education", y="count", text="count", color="count", color_continuous_scale="sunset")
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Education",
        yaxis_title="Count"
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

c3, c4 = st.columns(2)

with c3:
    st.markdown('<div class="panel"><div class="panel-title">Age Distribution</div><div class="panel-text">Understand the spread of candidate ages.</div>', unsafe_allow_html=True)
    fig3 = px.histogram(plot_df, x="age", nbins=20, color_discrete_sequence=["#f59e0b"])
    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        xaxis_title="Age",
        yaxis_title="Count"
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c4:
    st.markdown('<div class="panel"><div class="panel-title">Top 10 Candidates by Votes</div><div class="panel-text">Candidates with the highest total vote counts.</div>', unsafe_allow_html=True)
    top_df = plot_df[["name", "party", "state", "constituency", "total_votes"]].sort_values("total_votes", ascending=False).head(10)
    fig4 = px.bar(top_df, x="name", y="total_votes", text="total_votes", color="total_votes", color_continuous_scale="tealgrn")
    fig4.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Candidate",
        yaxis_title="Votes"
    )
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="panel"><div class="panel-title">Candidate Table</div><div class="panel-text">Detailed candidate-level data for analysis and screenshots.</div>', unsafe_allow_html=True)
show_cols = ["name", "party", "state", "constituency", "gender", "age", "education", "criminal_cases", "total_votes", "winner"]
st.dataframe(plot_df[show_cols].sort_values("total_votes", ascending=False), use_container_width=True)
st.download_button(
    "Download Candidate Insights CSV",
    data=plot_df[show_cols].to_csv(index=False).encode("utf-8"),
    file_name="candidate_insights.csv",
    mime="text/csv"
)
st.markdown('</div>', unsafe_allow_html=True)

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")