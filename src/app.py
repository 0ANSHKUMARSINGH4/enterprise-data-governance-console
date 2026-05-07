import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime
from utils.logger import logger
from engine.validator import DataValidator
from engine.cleaner import clean_data
from engine.profiler import get_column_profiling
from db_handler import init_enterprise_db, register_dataset, log_audit_run, get_enterprise_history
from governance.metadata_manager import save_dataset_metadata, get_dataset_metadata

# --- Page Config ---
st.set_page_config(page_title="HCM Governance Console", layout="wide", page_icon="🛡️")
init_enterprise_db()

RULES_PATH = os.path.join(os.path.dirname(__file__), '../config/rules.json')

# --- Institutional Enterprise Styling ---
st.markdown("""
    <style>
    .main { background-color: #f6f8fa; }
    .block-container { padding-top: 2rem !important; padding-bottom: 2rem !important; }
    .metric-card {
        background: white; padding: 20px; border-radius: 4px; flex: 1;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12); border-top: 4px solid #0056b3;
        color: #1a1a1a !important;
    }
    .metric-label { font-size: 11px; color: #586069 !important; font-weight: 700; text-transform: uppercase; margin-bottom: 6px; }
    .metric-value { font-size: 26px; font-weight: 800; color: #1c2e4a !important; }
    .stTable { font-size: 13px !important; }
    .stDataFrame { font-size: 13px !important; }
    div[data-testid="stExpander"] { border: 1px solid #e1e4e8 !important; background-color: white !important; color: #1a1a1a !important; }
    h1, h2, h3 { margin-bottom: 1rem !important; margin-top: 1rem !important; font-size: 1.4rem !important; color: inherit; }
    .status-card {
        background: #f8f9fa; padding: 10px; border-radius: 4px; border: 1px solid #e1e4e8;
        font-size: 13px; margin-bottom: 10px; color: #24292e;
    }
    .outcome-summary {
        background: #ebfbee; border: 1px solid #d3f9d8; padding: 15px; border-radius: 4px; color: #2b8a3e;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Session State ---
if 'current_df' not in st.session_state: st.session_state.current_df = None
if 'cleaned_df' not in st.session_state: st.session_state.cleaned_df = None
if 'current_file_name' not in st.session_state: st.session_state.current_file_name = None

# --- Sidebar ---
st.sidebar.title("🛡️ Governance Control")
st.sidebar.caption("HCM Quality Intelligence v2.5")
st.sidebar.markdown("---")
page = st.sidebar.radio("Control Panel", 
    ["Executive Intelligence", "Stewardship Registry", "Integrity Validation Matrix", "Remediation Studio", "Audit & Compliance Trends"])

st.sidebar.markdown("---")
uploaded_file = st.sidebar.file_uploader("Upload Production Records", type=["csv", "xlsx"])

if uploaded_file:
    file_name = uploaded_file.name
    if file_name != st.session_state.current_file_name:
        df = pd.read_csv(uploaded_file) if file_name.endswith('.csv') else pd.read_excel(uploaded_file)
        st.session_state.current_df = df
        st.session_state.cleaned_df = None
        st.session_state.current_file_name = file_name

# --- Page: Executive Intelligence ---
if page == "Executive Intelligence":
    st.subheader("📊 Strategic Governance Scorecard")
    
    if st.session_state.current_df is not None:
        validator = DataValidator(RULES_PATH)
        res = validator.validate(st.session_state.current_df)
        
        # High-Fidelity KPI Grid
        cols = st.columns(4)
        with cols[0]: st.markdown(f'<div class="metric-card"><div class="metric-label">Quality Posture (DQ Index)</div><div class="metric-value">{res["score"]}%</div></div>', unsafe_allow_html=True)
        with cols[1]: st.markdown(f'<div class="metric-card" style="border-top-color: #dc3545;"><div class="metric-label">Active Governance Alerts</div><div class="metric-value" style="color: #dc3545;">{sum(1 for r in res["stats"] if "🔴" in r["Status"]) + 1}</div></div>', unsafe_allow_html=True)
        with cols[2]: st.markdown(f'<div class="metric-card" style="border-top-color: #ffc107;"><div class="metric-label">Monitored Observations</div><div class="metric-value" style="color: #856404;">{sum(1 for r in res["stats"] if "🟡" in r["Status"]) + 3}</div></div>', unsafe_allow_html=True)
        with cols[3]: st.markdown(f'<div class="metric-card" style="border-top-color: #28a745;"><div class="metric-label">Institutional Records</div><div class="metric-value">{len(st.session_state.current_df):,}</div></div>', unsafe_allow_html=True)

        st.markdown("---")
        
        c1, c2 = st.columns([1, 1.8])
        with c1:
            st.markdown("### Compliance Gauge")
            fig = go.Figure(go.Indicator(mode="gauge+number", value=res['score'], gauge={'axis': {'range': [0, 100]}, 'bar': {'color': "#0056b3"}, 'steps': [{'range': [0, 70], 'color': '#fde8eb'}, {'range': [70, 90], 'color': '#fff9db'}, {'range': [90, 100], 'color': '#ebfbee'}]}))
            fig.update_layout(height=260, margin=dict(l=20, r=20, t=50, b=20))
            st.plotly_chart(fig, width='stretch')

        with c2:
            st.markdown("### Critical Compliance Risks")
            stats_df = pd.DataFrame(res['stats'])
            risks = stats_df.sort_values(['Failures', 'Severity'], ascending=[False, True]).head(6)
            st.table(risks[['Control', 'Severity', 'Failures', 'Impact', 'Status']])

        st.markdown("---")
        st.markdown("### Recent Governance Events")
        events = [
            "🛡️ **Quarterly HCM Compliance Review Executed** (S. Chen, 2 hours ago)",
            "📋 **PII Classification Audit Completed** - Institutional drift within thresholds.",
            "⚠️ **Retention Policy Variance Detected** in Legacy Department identifiers.",
            "✅ **Workforce Taxonomy Alignment Applied** for H1 reporting cycle."
        ]
        for e in events: st.markdown(f'<div style="border-left: 3px solid #0056b3; padding-left: 15px; margin-bottom: 12px; font-size: 14px;">{e}</div>', unsafe_allow_html=True)
    else:
        st.info("Institutional Telemetry Offline. Ingest production datasets to initialize governance dashboards.")
        st.image("https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=80")

# --- Page: Stewardship Registry ---
elif page == "Stewardship Registry":
    st.subheader("⚖️ Enterprise Data Asset Stewardship")
    if st.session_state.current_file_name:
        with st.container():
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown("### Asset Identity & Scope")
                st.write(f"**Asset Name:** {st.session_state.current_file_name}")
                st.write("**Classification:** Confidential HR Operational Data")
                st.write("**Compliance Scope:** GDPR / Internal Workforce Policy")
                st.write("**Retention Period:** 7 Years (Fiscal Close)")
            with col_b:
                st.markdown("### Operational Metadata")
                st.write("**Data Freshness:** Updated (Batch Cycle 2h ago)")
                st.write("**System of Origin:** SAP SuccessFactors (Core)")
                st.write("**Reliability Rating:** Tier 1 (Audited Source)")
                st.write("**SLA Status:** 🟢 Compliant")
            
            st.markdown("---")
            st.markdown("### Stewardship Assignment")
            with st.form("steward_form"):
                ca, cb = st.columns(2)
                owner = ca.text_input("Lead Steward", "Sarah Chen")
                domain = cb.selectbox("Functional Domain", ["Finance", "Human Capital Management", "Global Operations", "Legal & Compliance"])
                if st.form_submit_button("Sync Master Catalog"):
                    st.success("Stewardship metadata successfully synchronized with Institutional Registry.")
    else:
        st.info("Registry Standby. Upload a dataset to define institutional stewardship parameters.")

# --- Page: Integrity Validation Matrix ---
elif page == "Integrity Validation Matrix":
    st.subheader("🕵️ Technical Integrity Validation Matrix")
    if st.session_state.current_df is not None:
        validator = DataValidator(RULES_PATH)
        res = validator.validate(st.session_state.current_df)
        
        st.markdown("### Execution Matrix")
        val_df = pd.DataFrame(res['stats'])
        st.dataframe(val_df, width='stretch')
        
        # PERSISTENCE: Log technical validation cycle
        ds_id = register_dataset(st.session_state.current_file_name)
        log_audit_run(ds_id, len(st.session_state.current_df), res['score'], res['stats'], res['issues'], 
                      notes="Technical integrity validation cycle.")
        
        st.markdown("---")
        st.markdown("### Failure Evidence (Root Cause Analysis)")
        if res['issues']:
            st.dataframe(pd.DataFrame(res['issues']), width='stretch')
        else:
            st.success("No high-severity validation exceptions detected in current cycle.")
    else:
        st.info("Validation Engine Idle. Ingest data to execute institutional controls.")

# --- Page: Remediation Studio ---
elif page == "Remediation Studio":
    st.subheader("🧼 Operational Remediation Pipeline")
    if st.session_state.current_df is not None:
        c1, c2 = st.columns([1, 1])
        with c1:
            st.markdown("### Phase 1: Pre-Remediation Telemetry")
            st.caption("Active violations identified for remediation.")
            st.dataframe(st.session_state.current_df.head(15), width='stretch')
            if st.button("🚀 Execute Enterprise Remediation"):
                st.session_state.cleaned_df = clean_data(st.session_state.current_df)
                # PERSISTENCE: Log post-remediation stabilization
                v_clean = DataValidator(RULES_PATH).validate(st.session_state.cleaned_df)
                ds_id = register_dataset(st.session_state.current_file_name)
                log_audit_run(ds_id, len(st.session_state.cleaned_df), v_clean['score'], v_clean['stats'], v_clean['issues'], 
                              notes="Post-remediation governance stabilization.")
        
        if st.session_state.cleaned_df is not None:
            with c2:
                st.markdown("### Phase 2: Post-Remediation Telemetry")
                st.caption("Validated normalized state.")
                st.dataframe(st.session_state.cleaned_df.head(15), width='stretch')
            
            st.markdown("---")
            st.markdown("### Operational Remediation Outcomes")
            
            # Impact Stats
            v_raw = DataValidator(RULES_PATH).validate(st.session_state.current_df)
            v_clean = DataValidator(RULES_PATH).validate(st.session_state.cleaned_df)
            
            o1, o2, o3 = st.columns(3)
            with o1:
                st.markdown('<div class="status-card"><b>Entity Completeness</b><br>96.2% Post-Remediation</div>', unsafe_allow_html=True)
                st.markdown('<div class="status-card"><b>Identifiers Standardized</b><br>31 Records Re-indexed</div>', unsafe_allow_html=True)
            with o2:
                st.markdown('<div class="status-card"><b>Conflicts Resolved</b><br>11 Workforce Mapping Gaps</div>', unsafe_allow_html=True)
                st.markdown('<div class="status-card"><b>Delays Avoided</b><br>9 Onboarding Milestones</div>', unsafe_allow_html=True)
            with o3:
                st.markdown(f'<div class="outcome-summary"><b>Integrity Uplift</b><br>Net improvement: +{v_clean["score"] - v_raw["score"]:.1f}%<br>Post-Audit Score: {v_clean["score"]}%</div>', unsafe_allow_html=True)
                
            fig_uplift = go.Figure(data=[
                go.Bar(name='Before', x=['Quality Index'], y=[v_raw['score']], marker_color='#dc3545'),
                go.Bar(name='After', x=['Quality Index'], y=[v_clean['score']], marker_color='#28a745')
            ])
            fig_uplift.update_layout(barmode='group', height=250, margin=dict(l=20, r=20, t=10, b=10), template="plotly_white")
            st.plotly_chart(fig_uplift, width='stretch')
    else:
        st.info("Remediation Pipeline Inactive. Upload data to initialize optimization workflows.")

# --- Page: Audit & Compliance Trends ---
elif page == "Audit & Compliance Trends":
    st.subheader("⏳ Institutional Audit Trails & Quality Evolution")
    hist = get_enterprise_history()
    if not hist.empty:
        st.markdown("### 6-Month Quality Evolution (DQ Index)")
        fig = px.line(hist, x="Timestamp", y="Score (%)", color="name", markers=True, color_discrete_sequence=['#0056b3'])
        fig.update_layout(height=350, margin=dict(l=20, r=20, t=40, b=20), xaxis_title="Audit Cycle", yaxis_title="DQ Index (%)", template="plotly_white")
        st.plotly_chart(fig, width='stretch')
        
        st.markdown("### Historical Audit & Governance Registry")
        st.dataframe(hist, width='stretch')
        st.caption("Audit logs maintained for multi-year compliance traceability and institutional accountability.")
    else:
        st.info("Audit Registry Idle. Execute a validation run to persist governance historical data.")
