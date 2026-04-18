import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Winning Patterns",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

@st.cache_data
def load_data():
    return pd.read_csv(Path("data") / "cleaned_lok_sabha_2019.csv")

df = load_data()
df["winner_label"] = df["winner"].apply(lambda x: "Winner" if x == 1 else "Not Winner")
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
        radial-gradient(circle at top left, rgba(16, 185, 129, 0.12), transparent 24%),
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

st.markdown('<div class="title">🏆 Winning Patterns</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Understand which signals align with winning outcomes across candidates.</div>', unsafe_allow_html=True)

winners_with_cases = int((winners["criminal_cases"] > 0).sum())
avg_age_winners = winners["age"].mean()
avg_votes_winners = winners["total_votes"].mean()

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="metric-card"><div class="metric-label">Winners with Criminal Cases</div><div class="metric-value">{}</div></div>'.format(winners_with_cases), unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-label">Average Winner Age</div><div class="metric-value">{:.1f}</div></div>'.format(avg_age_winners), unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><div class="metric-label">Average Winner Votes</div><div class="metric-value">{:,.0f}</div></div>'.format(avg_votes_winners), unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="panel"><div class="panel-title">Criminal Cases vs Winning Status</div><div class="panel-text">Compare winning outcomes for candidates with and without criminal cases.</div>', unsafe_allow_html=True)
    df["has_criminal_case"] = df["criminal_cases"].apply(lambda x: "Yes" if pd.notna(x) and x > 0 else "No")
    crime_df = pd.crosstab(df["has_criminal_case"], df["winner_label"]).reset_index()
    melted = crime_df.melt(id_vars="has_criminal_case", var_name="status", value_name="count")
    fig1 = px.bar(melted, x="has_criminal_case", y="count", color="status", barmode="group", color_discrete_sequence=["#22c55e", "#60a5fa"])
    fig1.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        xaxis_title="Has Criminal Case",
        yaxis_title="Count"
    )
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="panel"><div class="panel-title">Average Votes by Winning Status</div><div class="panel-text">Winning candidates should show much higher total vote counts.</div>', unsafe_allow_html=True)
    vote_compare = df.groupby("winner_label", as_index=False)["total_votes"].mean()
    fig2 = px.bar(vote_compare, x="winner_label", y="total_votes", text="total_votes", color="winner_label", color_discrete_sequence=["#f59e0b", "#6366f1"])
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        showlegend=False,
        xaxis_title="Status",
        yaxis_title="Average Votes"
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

c3, c4 = st.columns(2)

with c3:
    st.markdown('<div class="panel"><div class="panel-title">Age vs Total Votes</div><div class="panel-text">Explore whether age shows any visible pattern with total votes.</div>', unsafe_allow_html=True)
    scatter_df = df[["age", "total_votes", "winner_label"]].dropna()
    fig3 = px.scatter(scatter_df, x="age", y="total_votes", color="winner_label", opacity=0.75, color_discrete_sequence=["#38bdf8", "#f97316"])
    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        xaxis_title="Age",
        yaxis_title="Total Votes"
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c4:
    st.markdown('<div class="panel"><div class="panel-title">Education Among Winners</div><div class="panel-text">Top education levels represented among winning candidates.</div>', unsafe_allow_html=True)
    edu_df = winners["education"].value_counts().reset_index().head(10)
    edu_df.columns = ["education", "count"]
    fig4 = px.bar(edu_df, x="education", y="count", text="count", color="count", color_continuous_scale="greens")
    fig4.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Education",
        yaxis_title="Winner Count"
    )
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="panel"><div class="panel-title">Pattern Summary Table</div><div class="panel-text">Quick analytical summary comparing winners and non-winners.</div>', unsafe_allow_html=True)
summary = df.groupby("winner_label", as_index=False).agg(
    avg_age=("age", "mean"),
    avg_criminal_cases=("criminal_cases", "mean"),
    avg_total_votes=("total_votes", "mean"),
    candidate_count=("name", "count")
)
st.dataframe(summary, use_container_width=True)
st.download_button(
    "Download Winning Pattern Summary CSV",
    data=summary.to_csv(index=False).encode("utf-8"),
    file_name="winning_pattern_summary.csv",
    mime="text/csv"
)
st.markdown('</div>', unsafe_allow_html=True)

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")