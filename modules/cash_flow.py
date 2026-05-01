import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from data.financial_data import (
    MONTHLY_INCOME, MONTHLY_EXPENSES, SURPLUS_DEPLOYMENT,
    TOTAL_MONTHLY_INCOME, TOTAL_MONTHLY_EXPENSES, MONTHLY_SURPLUS,
    SALARY, GOALS,
)


def fmt_inr(amount: float) -> str:
    if amount >= 1_00_00_000:
        return f"₹{amount/1_00_00_000:.2f} Cr"
    if amount >= 1_00_000:
        return f"₹{amount/1_00_000:.2f} L"
    return f"₹{amount:,.0f}"


def _income_waterfall() -> go.Figure:
    sources  = [s["source"] for s in MONTHLY_INCOME]
    amounts  = [s["amount"] for s in MONTHLY_INCOME]

    colors = ["#2563EB", "#16A34A", "#059669", "#7C3AED"]

    fig = go.Figure(go.Bar(
        x=sources,
        y=amounts,
        marker_color=colors,
        text=[fmt_inr(a) for a in amounts],
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>₹%{y:,.0f}/month<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Monthly Income — All Sources", font=dict(size=16)),
        yaxis=dict(title="Amount (₹)", tickformat=",.0f"),
        xaxis=dict(title=""),
        margin=dict(t=60, b=20),
        height=360,
        plot_bgcolor="#0F172A",
        paper_bgcolor="#0F172A",
        font=dict(color="#E2E8F0"),
        xaxis_gridcolor="#1E293B",
        yaxis_gridcolor="#1E293B",
    )
    return fig


def _expense_donut() -> go.Figure:
    labels  = [e["item"] for e in MONTHLY_EXPENSES]
    values  = [e["amount"] for e in MONTHLY_EXPENSES]
    colors  = ["#EF4444", "#F97316", "#EAB308", "#8B5CF6", "#6B7280"]

    fig = go.Figure(go.Pie(
        labels=labels,
        values=values,
        hole=0.55,
        marker_colors=colors,
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}/month<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Monthly Expenses Breakdown", font=dict(size=16)),
        showlegend=False,
        margin=dict(t=50, b=20, l=20, r=20),
        height=360,
        plot_bgcolor="#0F172A",
        paper_bgcolor="#0F172A",
        font=dict(color="#E2E8F0"),
        annotations=[dict(
            text=f"<b>{fmt_inr(TOTAL_MONTHLY_EXPENSES)}</b><br>total",
            x=0.5, y=0.5, font_size=13, showarrow=False,
        )],
    )
    return fig


def _surplus_sankey() -> go.Figure:
    """Surplus flow: income → expenses + surplus → deployments."""
    node_labels = [
        "Total Income",          # 0
        "Expenses",              # 1
        "Monthly Surplus",       # 2
        "Tata Ethical Fund SIP", # 3
        "US Equity SIP",         # 4
        "Physical Gold",         # 5
        "Next Property Fund",    # 6
        "Liquid / Opportunity",  # 7
    ]
    node_colors = [
        "#2563EB", "#EF4444", "#16A34A",
        "#7C3AED", "#059669", "#D97706", "#0EA5E9", "#94A3B8",
    ]
    sources = [0, 0, 2, 2, 2, 2, 2]
    targets = [1, 2, 3, 4, 5, 6, 7]
    values  = [
        TOTAL_MONTHLY_EXPENSES,
        MONTHLY_SURPLUS,
        75_000, 25_000, 10_000, 100_000, 47_000,
    ]
    fig = go.Figure(go.Sankey(
        node=dict(
            pad=20, thickness=22,
            label=node_labels,
            color=node_colors,
        ),
        link=dict(
            source=sources,
            target=targets,
            value=values,
            color=["rgba(239,68,68,0.4)", "rgba(22,163,74,0.4)",
                   "rgba(124,58,237,0.35)", "rgba(5,150,105,0.35)",
                   "rgba(217,119,6,0.35)", "rgba(14,165,233,0.35)",
                   "rgba(148,163,184,0.35)"],
        ),
    ))
    fig.update_layout(
        title=dict(text="Monthly Cash Flow — Sankey", font=dict(size=16)),
        margin=dict(t=60, b=20),
        height=400,
        paper_bgcolor="#0F172A",
        font=dict(color="#E2E8F0"),
    )
    return fig


def _deployment_progress():
    st.subheader("Surplus Deployment Plan")
    st.caption("Target monthly deployment vs current surplus")

    total_deployed = sum(d["monthly"] for d in SURPLUS_DEPLOYMENT)

    for item in SURPLUS_DEPLOYMENT:
        pct = item["monthly"] / MONTHLY_SURPLUS
        col1, col2, col3 = st.columns([2.5, 1, 1])
        with col1:
            st.markdown(f"**{item['allocation']}**")
            st.caption(item["purpose"])
        with col2:
            st.metric("Monthly", fmt_inr(item["monthly"]))
        with col3:
            st.metric("Annual", fmt_inr(item["annual"]))
        st.progress(min(pct, 1.0), text=f"{pct*100:.0f}% of surplus")

    st.divider()
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Total Surplus", fmt_inr(MONTHLY_SURPLUS))
    col_b.metric("Total Deployed", fmt_inr(total_deployed))
    remaining = MONTHLY_SURPLUS - total_deployed
    col_c.metric("Undeployed", fmt_inr(remaining), delta="Available for opportunities")


def _goals_progress():
    st.subheader("Financial Goals — Progress")
    priority_icon = {"HIGH": "🔴", "MEDIUM": "🟡", None: "🟢"}

    for bucket, label in [("short_term", "Short Term (0-12 months)"),
                           ("medium_term", "Medium Term (1-3 years)"),
                           ("long_term", "Long Term (5-20 years)")]:
        st.markdown(f"##### {label}")
        for g in GOALS[bucket]:
            target  = g["target"]
            current = g.get("current", 0)
            pct     = min(current / target, 1.0) if target > 0 else 0
            icon    = priority_icon.get(g.get("priority"), "🟢")

            col1, col2, col3 = st.columns([3, 1.2, 1.2])
            with col1:
                st.markdown(f"**{icon} {g['goal']}**")
                st.caption(f"Deadline: {g['deadline']}")
            with col2:
                st.metric("Target",  fmt_inr(target))
            with col3:
                st.metric("Current", fmt_inr(current))
            bar_text = f"{pct*100:.0f}% — {fmt_inr(target - current)} remaining"
            st.progress(pct, text=bar_text)
        st.markdown("")


def _salary_structure():
    st.subheader("Salary Structure — Eureka Forbes (Post 8% Increment)")
    col1, col2 = st.columns(2)
    with col1:
        data = {
            "Component": ["Basic", "HRA", "Special Allowance", "Fixed Gross"],
            "Monthly (₹)": [
                fmt_inr(SALARY["basic_monthly"]),
                fmt_inr(SALARY["hra_monthly"]),
                fmt_inr(SALARY["special_allowance"]),
                fmt_inr(SALARY["fixed_gross"]),
            ],
        }
        st.table(pd.DataFrame(data))
    with col2:
        deductions = {
            "Deduction": ["Provident Fund", "Professional Tax", "TDS", "Net In-Hand"],
            "Monthly (₹)": [
                fmt_inr(SALARY["pf_deduction"]),
                fmt_inr(SALARY["professional_tax"]),
                fmt_inr(SALARY["tds_monthly"]),
                fmt_inr(SALARY["net_in_hand"]),
            ],
        }
        st.table(pd.DataFrame(deductions))
        st.info(f"Annual CTC: **{fmt_inr(SALARY['ctc_annual'])}**")


def render():
    st.header("Cash Flow Tracker")
    st.caption("Monthly income, expenses, surplus and deployment — May 2026")

    # ── KPI row ──────────────────────────────────────────────────────────────
    savings_rate = MONTHLY_SURPLUS / TOTAL_MONTHLY_INCOME * 100
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Monthly Income",   fmt_inr(TOTAL_MONTHLY_INCOME))
    col2.metric("Total Monthly Expenses", fmt_inr(TOTAL_MONTHLY_EXPENSES))
    col3.metric("Monthly Surplus",        fmt_inr(MONTHLY_SURPLUS))
    col4.metric("Savings Rate",           f"{savings_rate:.1f}%",
                delta="Excellent — target >50%", delta_color="off")

    st.divider()

    # ── Income & Expense charts ───────────────────────────────────────────────
    col_l, col_r = st.columns(2)
    with col_l:
        st.plotly_chart(_income_waterfall(), use_container_width=True)
        inc_df = pd.DataFrame(MONTHLY_INCOME)
        inc_df["Monthly"] = inc_df["amount"].apply(fmt_inr)
        inc_df["Annual"]  = inc_df["annual"].apply(fmt_inr)
        st.dataframe(
            inc_df[["source", "Monthly", "Annual", "status"]].rename(
                columns={"source": "Source", "status": "Status"}
            ),
            use_container_width=True, hide_index=True,
        )

    with col_r:
        st.plotly_chart(_expense_donut(), use_container_width=True)
        exp_df = pd.DataFrame(MONTHLY_EXPENSES)
        exp_df["Monthly"] = exp_df["amount"].apply(fmt_inr)
        exp_df["% of Income"] = (exp_df["amount"] / TOTAL_MONTHLY_INCOME * 100).apply(
            lambda x: f"{x:.1f}%"
        )
        st.dataframe(
            exp_df[["item", "Monthly", "% of Income"]].rename(columns={"item": "Item"}),
            use_container_width=True, hide_index=True,
        )

    st.divider()

    # ── Sankey ───────────────────────────────────────────────────────────────
    st.plotly_chart(_surplus_sankey(), use_container_width=True)

    st.divider()

    # ── Surplus Deployment ────────────────────────────────────────────────────
    _deployment_progress()

    st.divider()

    # ── Goals Progress ────────────────────────────────────────────────────────
    _goals_progress()

    st.divider()

    # ── Salary Structure ──────────────────────────────────────────────────────
    with st.expander("Salary Structure Details", expanded=False):
        _salary_structure()

    # ── Special months alert ──────────────────────────────────────────────────
    st.info(
        "**May 2026 Special Month:** 8% increment applied + Performance Incentive "
        "₹3,82,500 (6-month prorata) → Net in hand **~₹6,40,225** this month only."
    )
