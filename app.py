import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AI Assistant Chatbot — Analytics & CFO Dashboard",
    page_icon="🤖",
    layout="wide",
)

# --- Header ---
st.title("AI Assistant Chatbot — Executive & Cost Analytics Dashboard")
st.caption(
    "Zippto Night Owl · Data Analyst (Gen AI) — Round 2 | "
    "Author: Jampala Thrisha | Local Architecture: Ollama + Llama 3.2"
)

# --- Sidebar Filters ---
st.sidebar.header("Dashboard Filters")
monthly_queries = st.sidebar.slider(
    "Projected Monthly Queries",
    min_value=10_000,
    max_value=500_000,
    value=100_000,
    step=10_000,
)
avg_tokens_per_query = st.sidebar.slider(
    "Avg Tokens per Interaction",
    min_value=400,
    max_value=3_000,
    value=1_200,
    step=100,
)
cloud_rate_per_1m = st.sidebar.selectbox(
    "Cloud API Tier ($ per 1M tokens)",
    options=[0.15, 0.30, 0.60, 2.50, 5.00],
    index=2,
    format_func=lambda x: f"${x:.2f} / 1M tokens",
)

test_status_filter = st.sidebar.multiselect(
    "Filter Test Cases by Status",
    options=["Passed"],
    default=["Passed"],
)

# --- Cost Calculations (Illustrative Model) ---
total_monthly_tokens_m = (monthly_queries * avg_tokens_per_query) / 1_000_000
monthly_cloud_cost = total_monthly_tokens_m * cloud_rate_per_1m
three_year_cloud_cost = monthly_cloud_cost * 36
local_three_year_tco_mid = 2_250.0  # Midpoint of $1,500–$3,000 estimate in report
three_year_savings = max(three_year_cloud_cost - local_three_year_tco_mid, 0.0)

# --- KPI Row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Monthly Token Volume", f"{total_monthly_tokens_m:,.1f}M")
col2.metric("Local Marginal API Cost", "$0.00 / mo")
col3.metric("Cloud API Est. Cost", f"${monthly_cloud_cost:,.2f} / mo")
col4.metric("Est. 3-Yr Savings (vs. Mid Local TCO)", f"${three_year_savings:,.0f}")

st.divider()

# --- Tabs ---
tab1, tab2, tab3 = st.tabs(
    ["CFO Cost Comparison", "Test Validation Matrix", "Architecture & Roadmap"]
)

with tab1:
    st.subheader("3-Year Cumulative Cost Projection (Illustrative)")
    months = list(range(1, 37))
    cost_df = pd.DataFrame(
        {
            "Month": months,
            "Hosted Cloud API ($)": [m * monthly_cloud_cost for m in months],
            "Local Ollama + Llama 3.2 ($)": [
                m * (local_three_year_tco_mid / 36) for m in months
            ],
        }
    ).set_index("Month")
    st.line_chart(cost_df)

    st.subheader("Monthly Comparison Table")
    comp_df = pd.DataFrame(
        [
            {
                "Dimension": "Marginal API Token Cost",
                "Hosted Cloud API": f"${monthly_cloud_cost:,.2f} / month",
                "Local Ollama + Llama 3.2": "$0.00 (unlimited internal queries)",
            },
            {
                "Dimension": "Data Sovereignty & Privacy",
                "Hosted Cloud API": "Prompts egress over public networks",
                "Local Ollama + Llama 3.2": "100% On-Premise / localhost only",
            },
            {
                "Dimension": "Network Dependency",
                "Hosted Cloud API": "Depends on ISP & vendor uptime",
                "Local Ollama + Llama 3.2": "100% Localhost High Availability",
            },
            {
                "Dimension": "3-Year TCO Estimate",
                "Hosted Cloud API": f"${three_year_cloud_cost:,.2f}",
                "Local Ollama + Llama 3.2": "$1,500 – $3,000 (electricity/upgrades)",
            },
        ]
    )
    st.dataframe(comp_df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Functional Test Matrix (TC-01 to TC-06)")
    test_data = pd.DataFrame(
        [
            {
                "Test ID": "TC-01",
                "Scenario": "Standard Factual Prompt",
                "Input Data": "What is the capital of India?",
                "Expected Outcome": "Returns 'New Delhi' with administrative detail",
                "Status": "Passed",
            },
            {
                "Test ID": "TC-02",
                "Scenario": "Empty Input Guard",
                "Input Data": '"" (Empty string)',
                "Expected Outcome": "HTML5 validation halts dispatch; retains focus",
                "Status": "Passed",
            },
            {
                "Test ID": "TC-03",
                "Scenario": "Whitespace Padding",
                "Input Data": '"   " (Spaces only)',
                "Expected Outcome": "Express middleware rejects with HTTP 400",
                "Status": "Passed",
            },
            {
                "Test ID": "TC-04",
                "Scenario": "Complex Multi-Part Query",
                "Input Data": "States and union territories breakdown",
                "Expected Outcome": "Structured list (28 states, 8 UTs)",
                "Status": "Passed",
            },
            {
                "Test ID": "TC-05",
                "Scenario": "Daemon Downtime Recovery",
                "Input Data": "Prompt with Ollama daemon stopped",
                "Expected Outcome": "Graceful HTTP 500 error bubble in UI",
                "Status": "Passed",
            },
            {
                "Test ID": "TC-06",
                "Scenario": "Script Injection Defense",
                "Input Data": '<script>alert("XSS")</script>',
                "Expected Outcome": "Rendered as plain text; zero execution",
                "Status": "Passed",
            },
        ]
    )
    filtered_tests = test_data[test_data["Status"].isin(test_status_filter)]
    st.dataframe(filtered_tests, use_container_width=True, hide_index=True)
    st.success(f"Showing {len(filtered_tests)} of {len(test_data)} verified test cases.")

with tab3:
    st.subheader("3-Tier Decoupled Architecture")
    st.markdown(
        """
        - **Tier 1 (Frontend):** HTML5, CSS3, Vanilla JS (`index.html`, `style.css`, `script.js`)
        - **Tier 2 (Middleware):** Node.js & Express.js (`POST /api/chat` on port `3000`)
        - **Tier 3 (Local Inference):** Ollama + Meta Llama 3.2 (`POST /api/generate` on port `11434`)
        """
    )
    st.subheader("Phased Rollout Roadmap")
    st.markdown(
        """
        1. **Phase 1 (Immediate Pilot):** Internal analyst deployment at $0 incremental API license cost.
        2. **Phase 2 (RAG & Governance):** Connect internal PDFs/CSVs via ChromaDB/Faiss.
        3. **Phase 3 (Production Scaling):** GPU acceleration, telemetry dashboard, and RBAC.
        """
    )
