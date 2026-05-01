import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from data.financial_data import (
    REAL_ESTATE, FINANCIAL_ASSETS, NET_WORTH_SUMMARY,
    GROWTH_RATES, MONTHLY_INVESTMENTS, RISK_FLAGS,
)


def fmt_inr(amount: float) -> str:
    """Format number as Indian Rupees with lakh/crore notation."""
    if amount >= 1_00_00_000:
        return f"₹{amount/1_00_00_000:.2f} Cr"
    if amount >= 1_00_000:
        return f"₹{amount/1_00_000:.2f} L"
    return f"₹{amount:,.0f}"


def _metric_card(col, label: str, value: str, delta: str = None, delta_color: str = "normal"):
    with col:
        st.metric(label=label, value=value, delta=delta, delta_color=delta_color)


def _build_asset_df() -> pd.DataFrame:
    rows = []
    for asset in REAL_ESTATE:
        rows.append({
            "Asset": asset["name"],
            "Category": "Real Estate",
            "Value": asset["current_value"],
            "Monthly Income": asset["monthly_income"],
            "Risk": "LOW",
        })
    for asset in FINANCIAL_ASSETS:
        rows.append({
            "Asset": asset["name"],
            "Category": asset["category"],
            "Value": asset["current_value"],
            "Monthly Income": asset["monthly_income"],
            "Risk": asset["risk"],
        })
    return pd.DataFrame(rows)


def _allocation_pie(df: pd.DataFrame) -> go.Figure:
    category_totals = df.groupby("Category")["Value"].sum().reset_index()
    colors = {
        "Real Estate":   "#2563EB",
        "Alternative":   "#DC2626",
        "Equity-India":  "#16A34A",
        "Equity-US":     "#059669",
        "Retirement":    "#7C3AED",
        "Crypto":        "#F59E0B",
    }
    fig = go.Figure(go.Pie(
        labels=category_totals["Category"],
        values=category_totals["Value"],
        hole=0.55,
        marker_colors=[colors.get(c, "#94A3B8") for c in category_totals["Category"]],
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>Value: ₹%{value:,.0f}<br>Share: %{percent}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Asset Allocation", font=dict(size=16)),
        showlegend=True,
        legend=dict(orientation="v", x=1.02),
        margin=dict(t=50, b=20, l=20, r=120),
        height=380,
        annotations=[dict(text=f"<b>{fmt_inr(NET_WORTH_SUMMARY['total'])}</b>", x=0.5, y=0.5,
                          font_size=14, showarrow=False)],
    )
    return fig


def _ten_year_projection() -> go.Figure:
    """Project net worth over 10 years with component breakdown."""
    years = list(range(0, 11))

    re_values, eq_in_values, eq_us_values, ret_values, alt_values, crypto_values, gold_values = (
        [] for _ in range(7)
    )

    re_start      = NET_WORTH_SUMMARY["real_estate"]
    eq_in_start   = 500_000
    eq_us_start   = 43_000
    pf_start      = 400_000
    nps_start     = 250_000
    car_start     = 1_500_000
    btc_start     = 60_000
    gold_start    = 0

    sip_equity_monthly  = MONTHLY_INVESTMENTS["indian_equity_sip"]
    sip_us_monthly      = MONTHLY_INVESTMENTS["us_equity_sip"]
    sip_gold_monthly    = MONTHLY_INVESTMENTS["gold"]
    sip_property_monthly= MONTHLY_INVESTMENTS["property_fund"]

    for y in years:
        # Existing assets compound growth
        re   = re_start      * (1 + GROWTH_RATES["real_estate"])   ** y
        # Property fund SIP accumulates and gets invested at year-end
        prop_sip = sip_property_monthly * 12 * (
            ((1 + GROWTH_RATES["real_estate"]) ** y - 1) / GROWTH_RATES["real_estate"]
        ) if y > 0 else 0

        eq_in = eq_in_start  * (1 + GROWTH_RATES["indian_equity"]) ** y + (
            sip_equity_monthly * 12 * (
                ((1 + GROWTH_RATES["indian_equity"]) ** y - 1) / GROWTH_RATES["indian_equity"]
            ) if y > 0 else 0
        )
        eq_us = eq_us_start  * (1 + GROWTH_RATES["us_equity"])     ** y + (
            sip_us_monthly * 12 * (
                ((1 + GROWTH_RATES["us_equity"]) ** y - 1) / GROWTH_RATES["us_equity"]
            ) if y > 0 else 0
        )
        pf  = pf_start       * (1 + GROWTH_RATES["pf"])            ** y
        nps = nps_start      * (1 + GROWTH_RATES["nps"])            ** y
        # Car scheme ends in 5 years — no capital appreciation
        car = car_start if y <= 5 else 0
        btc = btc_start      * (1 + GROWTH_RATES["bitcoin"])       ** y
        gold = sip_gold_monthly * 12 * (
            ((1 + GROWTH_RATES["gold"]) ** y - 1) / GROWTH_RATES["gold"]
        ) if y > 0 else 0

        re_values.append(re + prop_sip)
        eq_in_values.append(eq_in)
        eq_us_values.append(eq_us)
        ret_values.append(pf + nps)
        alt_values.append(car)
        crypto_values.append(btc)
        gold_values.append(gold)

    total = [
        re_values[i] + eq_in_values[i] + eq_us_values[i] +
        ret_values[i] + alt_values[i] + crypto_values[i] + gold_values[i]
        for i in range(len(years))
    ]

    fig = go.Figure()
    components = [
        ("Real Estate",     re_values,     "#2563EB"),
        ("Indian Equity",   eq_in_values,  "#16A34A"),
        ("US Equity",       eq_us_values,  "#059669"),
        ("Retirement",      ret_values,    "#7C3AED"),
        ("Car Scheme",      alt_values,    "#DC2626"),
        ("Bitcoin",         crypto_values, "#F59E0B"),
        ("Gold",            gold_values,   "#D97706"),
    ]
    for name, vals, color in components:
        fig.add_trace(go.Bar(
            name=name, x=years, y=vals,
            marker_color=color,
            hovertemplate=f"<b>{name}</b><br>Year %{{x}}: ₹%{{y:,.0f}}<extra></extra>",
        ))
    fig.add_trace(go.Scatter(
        name="Total Net Worth", x=years, y=total,
        mode="lines+markers+text",
        line=dict(color="white", width=2.5, dash="dot"),
        marker=dict(size=7),
        text=[fmt_inr(v) for v in total],
        textposition="top center",
        textfont=dict(size=10),
        hovertemplate="<b>Total</b><br>Year %{x}: ₹%{y:,.0f}<extra></extra>",
    ))
    fig.update_layout(
        barmode="stack",
        title=dict(text="10-Year Net Worth Projection", font=dict(size=16)),
        xaxis=dict(title="Years from Now", tickmode="linear"),
        yaxis=dict(title="Value (₹)", tickformat=",.0f"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(t=80, b=50),
        height=460,
        plot_bgcolor="#0F172A",
        paper_bgcolor="#0F172A",
        font=dict(color="#E2E8F0"),
        xaxis_gridcolor="#1E293B",
        yaxis_gridcolor="#1E293B",
    )
    return fig


def _asset_table(df: pd.DataFrame):
    risk_color = {"HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
    display = df.copy()
    display["Value (₹)"]          = display["Value"].apply(fmt_inr)
    display["Monthly Income (₹)"] = display["Monthly Income"].apply(
        lambda x: fmt_inr(x) if x > 0 else "—"
    )
    display["Risk"] = display["Risk"].apply(lambda r: f"{risk_color.get(r, '⚪')} {r}")
    st.dataframe(
        display[["Asset", "Category", "Value (₹)", "Monthly Income (₹)", "Risk"]],
        use_container_width=True,
        hide_index=True,
    )


def render():
    st.header("Net Worth Dashboard")
    st.caption("As of May 2026 — values updated per financial profile")

    # ── KPI row ──────────────────────────────────────────────────────────────
    total      = NET_WORTH_SUMMARY["total"]
    real_estate= NET_WORTH_SUMMARY["real_estate"]
    fin_assets = NET_WORTH_SUMMARY["financial_assets"] + NET_WORTH_SUMMARY["car_scheme"]
    liabilities= NET_WORTH_SUMMARY["liabilities"]

    col1, col2, col3, col4 = st.columns(4)
    _metric_card(col1, "Total Net Worth",       fmt_inr(total),       "ZERO liabilities",  "off")
    _metric_card(col2, "Real Estate",           fmt_inr(real_estate), f"{real_estate/total*100:.0f}% of portfolio")
    _metric_card(col3, "Financial Assets",      fmt_inr(fin_assets),  f"{fin_assets/total*100:.0f}% of portfolio")
    _metric_card(col4, "Total Liabilities",     "₹0",                 "Debt free!", "off")

    st.divider()

    # ── Pie + Table ───────────────────────────────────────────────────────────
    df = _build_asset_df()
    col_left, col_right = st.columns([1, 1.1])

    with col_left:
        st.plotly_chart(_allocation_pie(df), use_container_width=True)

    with col_right:
        st.subheader("Asset Breakdown")
        _asset_table(df)

        # Income-generating assets summary
        income_total = sum(a["monthly_income"] for a in REAL_ESTATE) + \
                       sum(a["monthly_income"] for a in FINANCIAL_ASSETS)
        st.info(f"**Passive income from assets:** {fmt_inr(income_total)}/month  "
                f"({fmt_inr(income_total * 12)}/year)")

    st.divider()

    # ── 10-Year Projection ────────────────────────────────────────────────────
    st.plotly_chart(_ten_year_projection(), use_container_width=True)

    yr10 = NET_WORTH_SUMMARY["real_estate"] * (1.08**10) + \
           500_000 * (1.12**10) + 43_000 * (1.15**10) + \
           (75_000 * 12 * ((1.12**10 - 1) / 0.12)) + \
           (25_000 * 12 * ((1.15**10 - 1) / 0.15))
    target = 50_000_000
    st.success(
        f"At current trajectory, projected net worth in 10 years: **{fmt_inr(yr10 + 650_000)}** "
        f"— Goal of ₹5 Cr {'✅ ON TRACK' if yr10 > target else '🔄 requires sustained SIP discipline'}"
    )

    st.divider()

    # ── Risk Flags ────────────────────────────────────────────────────────────
    st.subheader("Active Risk Flags")
    severity_icon = {"HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
    cols = st.columns(2)
    for i, flag in enumerate(RISK_FLAGS):
        with cols[i % 2]:
            icon = severity_icon.get(flag["severity"], "⚪")
            with st.container(border=True):
                st.markdown(f"**{icon} {flag['flag']}**")
                st.caption(f"Action: {flag['action']}")
