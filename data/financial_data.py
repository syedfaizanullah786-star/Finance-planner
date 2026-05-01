"""
Syed Faizanullah — Personal Finance Data
Source: Financial Profile May 2026
"""

from datetime import date

PROFILE = {
    "name": "Syed Faizanullah",
    "as_of": date(2026, 5, 1),
}

# ── ASSETS ──────────────────────────────────────────────────────────────────

REAL_ESTATE = [
    {"name": "Noida Flat",   "purchase_price": None, "current_value": 6_500_000, "monthly_income": 34_000,  "notes": "Fully paid"},
    {"name": "Delhi Shop",   "purchase_price": 1_900_000, "current_value": 2_200_000, "monthly_income": 12_000,  "notes": "Cash purchase"},
    {"name": "Land (Delhi)", "purchase_price":   950_000, "current_value": 1_900_000, "monthly_income": 0,      "notes": "No income"},
]

FINANCIAL_ASSETS = [
    {"name": "Car Rental Scheme", "current_value": 1_500_000, "monthly_income": 38_000, "category": "Alternative",  "risk": "HIGH",   "notes": "₹38K/month for 5 years — monitor"},
    {"name": "Indian Equity",     "current_value":   500_000, "monthly_income": 0,      "category": "Equity-India", "risk": "MEDIUM", "notes": "Net of ₹3L loss — active trading"},
    {"name": "US Stocks",         "current_value":    43_000, "monthly_income": 0,      "category": "Equity-US",   "risk": "HIGH",   "notes": "Quantum computing — review needed"},
    {"name": "PF Balance",        "current_value":   400_000, "monthly_income": 0,      "category": "Retirement",  "risk": "LOW",    "notes": "Check old employer accounts on EPFO"},
    {"name": "NPS Balance",       "current_value":   250_000, "monthly_income": 0,      "category": "Retirement",  "risk": "LOW",    "notes": "Active account — PRAN available"},
    {"name": "Bitcoin",           "current_value":    60_000, "monthly_income": 0,      "category": "Crypto",      "risk": "HIGH",   "notes": "Halal per major scholars — hold"},
]

NET_WORTH_SUMMARY = {
    "real_estate":    10_600_000,
    "car_scheme":      1_500_000,
    "financial_assets":1_210_000,
    "total":          13_310_000,
    "liabilities":    0,
}

# ── INCOME ───────────────────────────────────────────────────────────────────

MONTHLY_INCOME = [
    {"source": "Eureka Forbes Salary", "amount": 257_725, "annual": 3_092_700, "status": "Active"},
    {"source": "Noida Flat Rent",      "amount":  34_000, "annual":   408_000, "status": "Active"},
    {"source": "Delhi Shop Rent",      "amount":  12_000, "annual":   144_000, "status": "Active"},
    {"source": "Car Rental Scheme",    "amount":  38_000, "annual":   456_000, "status": "Active — monitor"},
]

TOTAL_MONTHLY_INCOME = 341_725

# ── EXPENSES ─────────────────────────────────────────────────────────────────

MONTHLY_EXPENSES = [
    {"item": "Rent — Navi Mumbai",         "amount": 25_000},
    {"item": "Kids School Fees (2 kids)",  "amount": 20_000},
    {"item": "Term Plan Premium",          "amount":  1_300},
    {"item": "Medical Insurance",          "amount":  1_300},
    {"item": "Food / Transport / Misc",    "amount": 32_400},
]

TOTAL_MONTHLY_EXPENSES = 80_000
MONTHLY_SURPLUS = 257_000  # profile stated value (conservative)

# ── SURPLUS DEPLOYMENT ────────────────────────────────────────────────────────

SURPLUS_DEPLOYMENT = [
    {"allocation": "Tata Ethical Fund SIP", "monthly": 75_000,  "annual":  900_000, "purpose": "Wealth creation"},
    {"allocation": "US Equity SIP",         "monthly": 25_000,  "annual":  300_000, "purpose": "Dollar diversification"},
    {"allocation": "Physical Gold",         "monthly": 10_000,  "annual":  120_000, "purpose": "Halal hedge"},
    {"allocation": "Next Property Fund",    "monthly": 100_000, "annual": 1_200_000,"purpose": "Next shop in 18 months"},
    {"allocation": "Liquid / Opportunity",  "monthly": 47_000,  "annual":  564_000, "purpose": "Emergency + deals"},
]

# ── SALARY STRUCTURE ─────────────────────────────────────────────────────────

SALARY = {
    "basic_monthly":       160_650,
    "hra_monthly":          80_325,
    "special_allowance":   122_170,
    "fixed_gross":         363_145,
    "pf_deduction":         19_278,
    "professional_tax":        200,
    "tds_monthly":          85_942,
    "net_in_hand":         257_725,
    "ctc_annual":        5_440_000,
}

# ── GROWTH RATE ASSUMPTIONS (for projection) ─────────────────────────────────

GROWTH_RATES = {
    "real_estate":    0.08,   # 8% pa
    "car_scheme":     0.00,   # fixed scheme — no capital appreciation
    "indian_equity":  0.12,   # 12% pa
    "us_equity":      0.15,   # 15% pa
    "pf":             0.0815, # 8.15% pa
    "nps":            0.10,   # 10% pa
    "bitcoin":        0.20,   # 20% pa — speculative
    "gold":           0.08,   # 8% pa
    "sip_equity":     0.12,   # Tata Ethical Fund SIP assumed return
    "salary_growth":  0.08,   # 8% pa increment
}

# Monthly SIP additions for projection
MONTHLY_INVESTMENTS = {
    "indian_equity_sip": 75_000,   # Tata Ethical Fund
    "us_equity_sip":     25_000,
    "gold":              10_000,
    "property_fund":    100_000,
}

# ── FINANCIAL GOALS ───────────────────────────────────────────────────────────

GOALS = {
    "short_term": [
        {"goal": "Emergency Buffer",    "target": 480_000,   "current": 0,       "deadline": "3 months",       "priority": "HIGH"},
        {"goal": "Advance Tax Payment", "target": 329_190,   "current": 0,       "deadline": "15 June 2026",   "priority": "HIGH"},
        {"goal": "Tata Ethical Fund SIP Start", "target": 75_000, "current": 0,  "deadline": "June 2026",      "priority": "MEDIUM"},
        {"goal": "US Equity SIP Start", "target": 25_000,   "current": 0,        "deadline": "June 2026",      "priority": "MEDIUM"},
    ],
    "medium_term": [
        {"goal": "Next Commercial Shop", "target": 2_500_000, "current": 0,      "deadline": "18 months"},
        {"goal": "Equity Corpus",        "target": 2_000_000, "current": 500_000,"deadline": "2 years"},
        {"goal": "US Equity Portfolio",  "target": 500_000,   "current": 43_000, "deadline": "2 years"},
    ],
    "long_term": [
        {"goal": "Net Worth ₹5 Cr",     "target": 50_000_000, "current": 13_310_000, "deadline": "10 years"},
        {"goal": "Equity Corpus ₹50L",  "target": 5_000_000,  "current": 500_000,    "deadline": "5 years"},
        {"goal": "NPS Corpus",          "target": 23_700_000, "current": 250_000,    "deadline": "Age 60 (~25 yrs)"},
    ],
}

# ── RISK FLAGS ────────────────────────────────────────────────────────────────

RISK_FLAGS = [
    {"flag": "Car Scheme Default Risk",        "severity": "HIGH",   "action": "Monitor monthly payment"},
    {"flag": "Rental Income Undeclared",        "severity": "HIGH",   "action": "Declare in ITR-2"},
    {"flag": "Advance Tax Unpaid ₹3.29L",      "severity": "HIGH",   "action": "Pay by 15 June 2026"},
    {"flag": "Quantum Stocks (Speculative)",    "severity": "MEDIUM", "action": "Consider exit"},
    {"flag": "Old PF Unclaimed",               "severity": "MEDIUM", "action": "Check EPFO portal"},
    {"flag": "79% Real Estate Concentration",  "severity": "MEDIUM", "action": "Rebalance via SIP"},
    {"flag": "Brother's Loan on CIBIL",        "severity": "MEDIUM", "action": "Ask him to refinance"},
    {"flag": "Bitcoin 30% Flat Tax",           "severity": "LOW",    "action": "Hold for now"},
]
