import streamlit as st

st.set_page_config(
    page_title="Syed's Finance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global dark theme overrides ───────────────────────────────────────────────
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] { background-color: #0F172A; color: #E2E8F0; }
    [data-testid="stSidebar"]          { background-color: #1E293B; }
    [data-testid="stMetricValue"]      { font-size: 1.4rem; font-weight: 700; }
    .stProgress > div > div            { background-color: #2563EB; }
    div[data-testid="stMetricDelta"]   { font-size: 0.78rem; }
    h1, h2, h3, h4, h5               { color: #F1F5F9; }
    .stDataFrame                       { border-radius: 8px; }
    hr                                 { border-color: #334155; }
    [data-testid="stAlert"]            { border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📊 Finance Dashboard")
    st.markdown("**Syed Faizanullah**")
    st.caption("Personal Finance · May 2026")
    st.divider()

    page = st.radio(
        "Navigate",
        options=[
            "🏠  Net Worth Dashboard",
            "💰  Cash Flow Tracker",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.caption("Net Worth")
    st.markdown("### ₹1.33 Cr")
    st.caption("Zero liabilities ✅")

    st.divider()
    st.caption("Monthly Surplus")
    st.markdown("### ₹2,57,000")
    st.caption("Savings rate ~75% 🔥")

    st.divider()
    st.markdown(
        "<small>Shariah-compliant investing only.<br>"
        "Data as of May 2026.</small>",
        unsafe_allow_html=True,
    )

# ── Page routing ──────────────────────────────────────────────────────────────
if "Net Worth" in page:
    from modules.net_worth import render
    render()
elif "Cash Flow" in page:
    from modules.cash_flow import render
    render()
