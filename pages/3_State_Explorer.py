import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="State Explorer",
    page_icon="📍",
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
        radial-gradient(circle at top left, rgba(168, 85, 247, 0.15), transparent 24%),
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

st.markdown('<div class="title">📍 State Explorer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Inspect one state at a time and compare winners, parties, and constituency outcomes.</div>', unsafe_allow_html=True)

states = sorted(winners["state"].dropna().unique())
selected_state = st.selectbox("Select State", states)

state_df = winners[winners["state"] == selected_state].copy()
party_counts = state_df["party"].value_counts().reset_index()
party_counts.columns = ["party", "seats"]

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="metric-card"><div class="metric-label">State</div><div class="metric-value">{}</div></div>'.format(selected_state), unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-label">Winning Constituencies</div><div class="metric-value">{}</div></div>'.format(len(state_df)), unsafe_allow_html=True)
with col3:
    top_party = party_counts.iloc[0]["party"] if not party_counts.empty else "N/A"
    st.markdown('<div class="metric-card"><div class="metric-label">Leading Party</div><div class="metric-value">{}</div></div>'.format(top_party), unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="panel"><div class="panel-title">Seat Distribution by Party</div><div class="panel-text">Which parties are strongest in this state.</div>', unsafe_allow_html=True)
    fig1 = px.bar(party_counts, x="party", y="seats", text="seats", color="seats", color_continuous_scale="purples")
    fig1.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Party",
        yaxis_title="Seats"
    )
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="panel"><div class="panel-title">Winner Votes by Constituency</div><div class="panel-text">Winning vote totals across constituencies in the selected state.</div>', unsafe_allow_html=True)
    votes_df = state_df[["constituency", "total_votes"]].sort_values("total_votes", ascending=False)
    fig2 = px.bar(votes_df, x="constituency", y="total_votes", text="total_votes", color="total_votes", color_continuous_scale="blues")
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Constituency",
        yaxis_title="Votes"
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="panel"><div class="panel-title">Winning Candidates in State</div><div class="panel-text">Detailed winner-level table for the selected state.</div>', unsafe_allow_html=True)
table_cols = ["constituency", "name", "party", "gender", "age", "education", "criminal_cases", "total_votes"]
st.dataframe(state_df[table_cols].sort_values("total_votes", ascending=False), use_container_width=True)
st.download_button(
    "Download State Explorer CSV",
    data=state_df[table_cols].to_csv(index=False).encode("utf-8"),
    file_name=f"{selected_state.lower().replace(' ', '_')}_winners.csv",
    mime="text/csv"
)
st.markdown('</div>', unsafe_allow_html=True)

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")