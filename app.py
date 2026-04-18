import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Election Results Analytics Dashboard",
    page_icon="🗳️",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_data
def load_data():
    cleaned_path = Path("data") / "cleaned_lok_sabha_2019.csv"
    raw_path = Path("data") / "Lok Sabha 2019.csv"

    if cleaned_path.exists():
        return pd.read_csv(cleaned_path)
    if raw_path.exists():
        df = pd.read_csv(raw_path)
        df.columns = [c.strip().lower().replace("\n", "_").replace(" ", "_") for c in df.columns]
        return df
    return None

df = load_data()

if df is not None:
    df.columns = [c.strip().lower() for c in df.columns]
    total_candidates = len(df)
    total_winners = int((pd.to_numeric(df["winner"], errors="coerce") == 1).sum()) if "winner" in df.columns else 542
    total_parties = int(df["party"].nunique()) if "party" in df.columns else 656
    total_states = int(df["state"].nunique()) if "state" in df.columns else 36
else:
    total_candidates = 8049
    total_winners = 542
    total_parties = 656
    total_states = 36

st.markdown("""
<style>
header, footer, #MainMenu {
    visibility: hidden;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(39, 76, 207, 0.18), transparent 24%),
        radial-gradient(circle at bottom left, rgba(89, 122, 255, 0.08), transparent 18%),
        linear-gradient(135deg, #050816 0%, #070b19 35%, #090d22 100%);
    color: white;
}

.block-container {
    padding-top: 1.2rem;
    padding-right: 1.4rem;
    padding-bottom: 1rem;
    padding-left: 1.4rem;
    max-width: 100%;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(11,16,36,0.98) 0%, rgba(7,11,24,0.99) 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
    width: 290px !important;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.3rem;
    padding-left: 0.9rem;
    padding-right: 0.9rem;
}

.hero-title {
    font-size: 52px;
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #ffffff;
    margin-top: 0.4rem;
    margin-bottom: 0.6rem;
}

.hero-subtitle {
    font-size: 19px;
    line-height: 1.6;
    color: #aab5d4;
    max-width: 980px;
    margin-bottom: 1.6rem;
}

.settings-row {
    display: flex;
    justify-content: flex-end;
    margin-bottom: 0.3rem;
}

.settings-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 10px 18px;
    border-radius: 999px;
    background: rgba(17, 20, 35, 0.82);
    border: 1px solid rgba(255,255,255,0.12);
    color: #ffffff;
    font-size: 15px;
    font-weight: 500;
    box-shadow: 0 8px 30px rgba(0,0,0,0.18);
}

.metric-box {
    background: linear-gradient(180deg, rgba(16,21,45,0.96) 0%, rgba(12,16,34,0.96) 100%);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 24px;
    padding: 22px 24px 18px 24px;
    min-height: 148px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.22);
}

.metric-top {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
}

.metric-icon {
    font-size: 24px;
}

.metric-label {
    font-size: 17px;
    color: #d8dff3;
    font-weight: 500;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 18px;
}

.metric-bar {
    height: 6px;
    width: 100%;
    border-radius: 999px;
    background: rgba(255,255,255,0.10);
    overflow: hidden;
}

.fill-blue {height: 100%; width: 78%; background: linear-gradient(90deg, #2e7cf2 0%, #65a6ff 100%);}
.fill-gold {height: 100%; width: 66%; background: linear-gradient(90deg, #e39a33 0%, #f5c15d 100%);}
.fill-purple {height: 100%; width: 74%; background: linear-gradient(90deg, #ab62eb 0%, #d593ff 100%);}
.fill-teal {height: 100%; width: 84%; background: linear-gradient(90deg, #49cabd 0%, #7be3d9 100%);}

.feature-card {
    background: linear-gradient(180deg, rgba(16,20,40,0.92) 0%, rgba(10,14,28,0.92) 100%);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 26px;
    padding: 24px;
    min-height: 230px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.20);
}

.feature-header {
    display: flex;
    gap: 18px;
    align-items: flex-start;
    margin-bottom: 18px;
}

.feature-icon {
    width: 78px;
    height: 78px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 34px;
    flex-shrink: 0;
}

.icon-blue {
    background: radial-gradient(circle at top left, rgba(72,139,255,0.32), rgba(16,28,60,0.95));
    border: 1px solid rgba(93,160,255,0.24);
    color: #5b9cff;
}
.icon-orange {
    background: radial-gradient(circle at top left, rgba(255,165,72,0.26), rgba(46,22,15,0.95));
    border: 1px solid rgba(255,180,93,0.18);
    color: #f6ae4f;
}
.icon-purple {
    background: radial-gradient(circle at top left, rgba(192,112,255,0.26), rgba(34,18,50,0.95));
    border: 1px solid rgba(210,145,255,0.18);
    color: #b874ff;
}
.icon-green {
    background: radial-gradient(circle at top left, rgba(90,224,174,0.22), rgba(16,42,36,0.95));
    border: 1px solid rgba(104,235,188,0.18);
    color: #5bd4a7;
}

.feature-title {
    font-size: 22px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
}

.feature-text {
    font-size: 17px;
    line-height: 1.6;
    color: #c3cde8;
}

div.stButton > button,
[data-testid="stSidebar"] div.stButton > button {
    width: 100%;
    height: 54px;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.12);
    background: linear-gradient(90deg, rgba(22,26,52,0.92) 0%, rgba(16,19,40,0.92) 100%);
    color: #ffffff;
    font-size: 16px;
    font-weight: 600;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.015);
}

div.stButton > button:hover,
[data-testid="stSidebar"] div.stButton > button:hover {
    border: 1px solid rgba(255,255,255,0.18);
    color: #ffffff;
}

.sidebar-brand {
    font-size: 17px;
    font-weight: 700;
    color: white;
    line-height: 1.35;
    margin-top: 0.3rem;
    margin-bottom: 0.4rem;
}

.sidebar-sub {
    font-size: 13px;
    color: #96a3c5;
    margin-bottom: 1.1rem;
}

.sidebar-divider {
    height: 1px;
    background: rgba(255,255,255,0.08);
    margin: 1rem 0 1rem 0;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🗳️")
    st.markdown('<div class="sidebar-brand">Election Results Analytics Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Professional election analytics dashboard</div>', unsafe_allow_html=True)

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Party_Analysis.py", label="Party Analysis", icon="📊")
    st.page_link("pages/2_Candidate_Insights.py", label="Candidate Insights", icon="👤")
    st.page_link("pages/3_State_Explorer.py", label="State Explorer", icon="📍")
    st.page_link("pages/4_Winning_Patterns.py", label="Winning Patterns", icon="🏆")

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    st.info("Use the navigation above to open each analytics module.")

st.markdown("""
<div class="settings-row">
    <div class="settings-pill">⚙️ <span>Settings</span> <span>⌄</span></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="hero-title">Election Results Analytics Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Analyze Lok Sabha 2019 results with a series of interactive visualizations and insights.</div>',
    unsafe_allow_html=True
)

m1, m2, m3, m4 = st.columns(4, gap="medium")

with m1:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-top">
            <div class="metric-icon">👥</div>
            <div class="metric-label">Total Candidates</div>
        </div>
        <div class="metric-value">{total_candidates:,}</div>
        <div class="metric-bar"><div class="fill-blue"></div></div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-top">
            <div class="metric-icon">🏆</div>
            <div class="metric-label">Winning Candidates</div>
        </div>
        <div class="metric-value">{total_winners:,}</div>
        <div class="metric-bar"><div class="fill-gold"></div></div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-top">
            <div class="metric-icon">🏛️</div>
            <div class="metric-label">Political Parties</div>
        </div>
        <div class="metric-value">{total_parties:,}</div>
        <div class="metric-bar"><div class="fill-purple"></div></div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-top">
            <div class="metric-icon">📍</div>
            <div class="metric-label">States Covered</div>
        </div>
        <div class="metric-value">{total_states:,}</div>
        <div class="metric-bar"><div class="fill-teal"></div></div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

r1c1, r1c2 = st.columns(2, gap="large")

with r1c1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-header">
            <div class="feature-icon icon-blue">📊</div>
            <div>
                <div class="feature-title">Party Analysis</div>
                <div class="feature-text">Seat share, total votes, and strongest parties.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View Party Analysis  ›", key="party_btn"):
        st.switch_page("pages/1_Party_Analysis.py")

with r1c2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-header">
            <div class="feature-icon icon-orange">👤</div>
            <div>
                <div class="feature-title">Candidate Insights</div>
                <div class="feature-text">Gender, education, candidate profiles, and top vote-getters.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View Candidate Insights  ›", key="candidate_btn"):
        st.switch_page("pages/2_Candidate_Insights.py")

st.write("")

r2c1, r2c2 = st.columns(2, gap="large")

with r2c1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-header">
            <div class="feature-icon icon-purple">📍</div>
            <div>
                <div class="feature-title">State Explorer</div>
                <div class="feature-text">Inspect one state at a time and compare winners.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Launch State Explorer  ›", key="state_btn"):
        st.switch_page("pages/3_State_Explorer.py")

with r2c2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-header">
            <div class="feature-icon icon-green">🏆</div>
            <div>
                <div class="feature-title">Winning Patterns</div>
                <div class="feature-text">Winning trends, criminal case patterns, and result signals.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Discover Patterns  ›", key="patterns_btn"):
        st.switch_page("pages/4_Winning_Patterns.py")