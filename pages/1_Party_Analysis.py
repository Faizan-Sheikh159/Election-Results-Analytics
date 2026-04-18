import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Party Analysis",
    page_icon="📊",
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
        radial-gradient(circle at top left, rgba(33, 64, 154, 0.22), transparent 30%),
        radial-gradient(circle at bottom right, rgba(126, 87, 194, 0.10), transparent 25%),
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

div.stButton > button:hover {
    border: 1px solid rgba(255,255,255,0.20);
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">📊 Party Analysis</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Explore seat counts, vote share, and top-performing political parties.</div>',
    unsafe_allow_html=True
)

parties = sorted(df["party"].dropna().unique())
selected_parties = st.multiselect("Filter Parties", parties, default=parties[:8])

filtered_df = df[df["party"].isin(selected_parties)] if selected_parties else df.copy()
filtered_winners = filtered_df[filtered_df["winner"] == 1].copy()

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="metric-card"><div class="metric-label">Filtered Parties</div><div class="metric-value">{}</div></div>'.format(filtered_df["party"].nunique()), unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-label">Seats Won</div><div class="metric-value">{}</div></div>'.format(len(filtered_winners)), unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><div class="metric-label">Total Votes</div><div class="metric-value">{:,}</div></div>'.format(int(filtered_df["total_votes"].sum())), unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="panel"><div class="panel-title">Top Parties by Seats</div><div class="panel-text">Seat count based only on winning candidates.</div>', unsafe_allow_html=True)
    seats_df = filtered_winners["party"].value_counts().reset_index()
    seats_df.columns = ["party", "seats_won"]
    seats_df = seats_df.head(10)

    fig1 = px.bar(
        seats_df,
        x="party",
        y="seats_won",
        text="seats_won",
        color="seats_won",
        color_continuous_scale="blues"
    )
    fig1.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Party",
        yaxis_title="Seats Won"
    )
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="panel"><div class="panel-title">Top Parties by Total Votes</div><div class="panel-text">Vote concentration across selected parties.</div>', unsafe_allow_html=True)
    votes_df = filtered_df.groupby("party", as_index=False)["total_votes"].sum().sort_values("total_votes", ascending=False).head(10)

    fig2 = px.bar(
        votes_df,
        x="party",
        y="total_votes",
        text="total_votes",
        color="total_votes",
        color_continuous_scale="purples"
    )
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        coloraxis_showscale=False,
        xaxis_title="Party",
        yaxis_title="Total Votes"
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="panel"><div class="panel-title">Party Summary Table</div><div class="panel-text">Useful for screenshots and proof on GitHub.</div>', unsafe_allow_html=True)
summary_df = filtered_df.groupby("party", as_index=False).agg(
    candidates=("name", "count"),
    total_votes=("total_votes", "sum")
)
seat_summary = filtered_winners.groupby("party", as_index=False).size()
seat_summary.columns = ["party", "seats_won"]

summary_df = summary_df.merge(seat_summary, on="party", how="left")
summary_df["seats_won"] = summary_df["seats_won"].fillna(0).astype(int)
summary_df = summary_df.sort_values(["seats_won", "total_votes"], ascending=False)

st.dataframe(summary_df, use_container_width=True)
st.download_button(
    "Download Party Summary CSV",
    data=summary_df.to_csv(index=False).encode("utf-8"),
    file_name="party_summary.csv",
    mime="text/csv"
)
st.markdown('</div>', unsafe_allow_html=True)

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")