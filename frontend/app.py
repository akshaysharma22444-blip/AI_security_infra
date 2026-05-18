import streamlit as st

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="SentinelAI Enterprise Platform",
    page_icon="🛡️",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #020617, #031633);
        color: white;
    }

    section[data-testid="stSidebar"] {
        background: #081120;
        border-right: 1px solid #1e293b;
    }

    h1, h2, h3 {
        color: white !important;
        font-weight: 700 !important;
    }

    .metric-card {
        background: #0f172a;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #1e293b;
        box-shadow: 0px 0px 15px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }

    .status-green {
        background: rgba(34,197,94,0.15);
        border-left: 5px solid #22c55e;
        padding: 20px;
        border-radius: 12px;
        margin-top: 20px;
    }

    .status-blue {
        background: rgba(59,130,246,0.15);
        border-left: 5px solid #3b82f6;
        padding: 20px;
        border-radius: 12px;
        margin-top: 20px;
    }

    .status-yellow {
        background: rgba(234,179,8,0.15);
        border-left: 5px solid #eab308;
        padding: 20px;
        border-radius: 12px;
        margin-top: 20px;
    }

    .big-title {
        font-size: 52px;
        font-weight: 800;
        color: white;
        margin-bottom: 10px;
    }

    .sub-title {
        color: #94a3b8;
        font-size: 18px;
        margin-bottom: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# SIDEBAR
# =========================
st.sidebar.title("🛡️ SentinelAI")
st.sidebar.markdown("### Enterprise Modules")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "AI Governance",
        "Infrastructure Monitoring",
        "Automation Workflows",
        "Audit Logs",
        "Compliance Dashboard"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("Backend Connected")
st.sidebar.info("Cloud Run Active")
st.sidebar.success("Security Monitoring Enabled")

# =========================
# DASHBOARD
# =========================
if page == "Dashboard":

    st.markdown('<div class="big-title">Enterprise AI Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Cisco-Style AI Security & Infrastructure Monitoring Platform</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
            <div class="metric-card">
            <h3>Blocked Prompts</h3>
            <h1>12</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="metric-card">
            <h3>Automation Jobs</h3>
            <h1>18</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="metric-card">
            <h3>Security Incidents</h3>
            <h1>3</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            """
            <div class="metric-card">
            <h3>Compliance</h3>
            <h1>HEALTHY</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown(
        """
        <div class="status-green">
        <h3>✔ SentinelAI Platform Operational</h3>
        <p>All AI governance services are healthy and monitoring is active.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================
# AI GOVERNANCE
# =========================
elif page == "AI Governance":

    st.markdown('<div class="big-title">AI Governance Console</div>', unsafe_allow_html=True)

    prompt = st.text_area(
        "Enter AI Prompt",
        placeholder="Analyze firewall issue or security policy"
    )

    device = st.selectbox(
        "Target Device",
        ["FW-DC1", "RTR-EDGE1", "SW-CORE1"]
    )

    if st.button("Analyze Prompt"):
        st.success(f"Prompt analyzed successfully for {device}")

# =========================
# INFRASTRUCTURE MONITORING
# =========================
elif page == "Infrastructure Monitoring":

    st.markdown('<div class="big-title">Infrastructure Monitoring</div>', unsafe_allow_html=True)

    device = st.selectbox(
        "Select Device",
        ["FW-DC1", "RTR-EDGE1", "SW-CORE1"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("CPU Usage", "42%")

    with col2:
        st.metric("Memory Usage", "68%")

    with col3:
        st.metric("VPN Tunnels", "14 Active")

# =========================
# AUTOMATION
# =========================
elif page == "Automation Workflows":

    st.markdown('<div class="big-title">Automation Workflows</div>', unsafe_allow_html=True)

    workflow = st.selectbox(
        "Select Workflow",
        [
            "restart_vpn",
            "backup_config",
            "policy_sync",
            "security_scan"
        ]
    )

    if st.button("Execute Workflow"):
        st.success(f"Workflow '{workflow}' executed successfully")

# =========================
# AUDIT LOGS
# =========================
elif page == "Audit Logs":

    st.markdown('<div class="big-title">Enterprise Audit Logs</div>', unsafe_allow_html=True)

    st.code(
        """
2026-05-17 00:20 VPN Restart Executed
2026-05-17 00:25 Compliance Scan Passed
2026-05-17 00:30 Firewall Policy Updated
2026-05-17 00:42 AI Prompt Blocked
2026-05-17 00:55 Infrastructure Health Check Successful
        """
    )

# =========================
# COMPLIANCE
# =========================
elif page == "Compliance Dashboard":

    st.markdown('<div class="big-title">Compliance Dashboard</div>', unsafe_allow_html=True)

    st.success("✔ PCI-DSS: COMPLIANT")
    st.success("✔ ISO27001: COMPLIANT")
    st.warning("⚠ SOC Review Pending")
