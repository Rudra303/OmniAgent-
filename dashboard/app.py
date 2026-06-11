import os
import sys
import time
from pathlib import Path
import streamlit as st

# Add the src directory to path so we can import omniagent
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from omniagent.config_manager import ConfigManager

st.set_page_config(page_title="OmniAgent Console", page_icon="⚡", layout="wide")

# Inject Custom CSS for Premium Look
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styling */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit Flair */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Main Container Glassmorphism */
    .stApp {
        background-color: #0d1117;
        background-image: radial-gradient(circle at 15% 50%, rgba(45, 20, 65, 0.1), transparent 25%),
                          radial-gradient(circle at 85% 30%, rgba(20, 45, 65, 0.1), transparent 25%);
        color: #c9d1d9;
    }

    /* Custom Cards */
    div.st-emotion-cache-1r6slb0, div.st-emotion-cache-12w0qpk {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid rgba(48, 54, 61, 0.5);
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    div.st-emotion-cache-1r6slb0:hover {
        border-color: rgba(88, 166, 255, 0.3);
        transform: translateY(-2px);
    }

    /* Buttons */
    div.stButton > button {
        background: linear-gradient(135deg, #238636, #2ea043);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #2ea043, #3fb950);
        box-shadow: 0 4px 15px rgba(46, 160, 67, 0.4);
        transform: scale(1.02);
    }
    div.stButton > button:active {
        transform: scale(0.98);
    }
    
    /* Delete Buttons */
    .btn-delete > div > button {
        background: linear-gradient(135deg, #da3633, #f85149);
    }
    .btn-delete > div > button:hover {
        background: linear-gradient(135deg, #f85149, #ff7b72);
        box-shadow: 0 4px 15px rgba(248, 81, 73, 0.4);
    }

    /* Inputs */
    .stTextInput input, .stSelectbox > div > div {
        background-color: #0d1117 !important;
        border: 1px solid #30363d !important;
        color: #c9d1d9 !important;
        border-radius: 8px !important;
        padding: 10px 14px !important;
    }
    .stTextInput input:focus, .stSelectbox > div > div:focus-within {
        border-color: #58a6ff !important;
        box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.2) !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    [data-testid="stSidebar"] .stRadio > div {
        gap: 12px;
    }
    [data-testid="stSidebar"] .stRadio label {
        padding: 12px 16px;
        border-radius: 8px;
        background: transparent;
        transition: background 0.2s;
        cursor: pointer;
    }
    [data-testid="stSidebar"] .stRadio label:hover {
        background: rgba(255, 255, 255, 0.05);
    }
    
    /* Headings */
    h1 {
        font-weight: 700 !important;
        background: -webkit-linear-gradient(45deg, #58a6ff, #a371f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem !important;
    }
    h2, h3 {
        color: #e6edf3 !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

# Load Config
config_manager = ConfigManager()

# Sidebar Navigation
with st.sidebar:
    st.markdown("<h2 style='text-align: center; margin-bottom: 30px;'>⚡ OmniAgent</h2>", unsafe_allow_html=True)
    page = st.radio("MENU", ["Dashboard", "Configuration", "API Keys", "Analytics"], label_visibility="collapsed")
    
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.caption("Version 0.1.0")
    st.caption("Status: **Online** 🟢")

# Main Header
col1, col2 = st.columns([3, 1])
with col1:
    st.title("Command Center")
    st.markdown(f"<p style='color: #8b949e; font-size: 1.1rem; margin-top: -10px;'>Active Environment: <b>{config_manager.get('platform', 'LangSmith').capitalize()}</b></p>", unsafe_allow_html=True)

if page == "Dashboard":
    # Metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Executions", "1,248", "+14% today")
    with m2:
        st.metric("Optimization Rate", "98.2%", "0.4%")
    with m3:
        st.metric("Tokens Processed", "4.2M", "-200K")
    with m4:
        st.metric("Active Models", "3", "Stable")
        
    st.markdown("---")
    st.subheader("Recent Activity")
    
    activity_data = [
        {"Time": "10:24 AM", "Agent": "Orchestrator", "Action": "Routed query to Evolution Agent", "Status": "✅ Success"},
        {"Time": "10:15 AM", "Agent": "Insights", "Action": "Analyzed 45 execution traces", "Status": "✅ Success"},
        {"Time": "09:52 AM", "Agent": "System", "Action": "Configuration updated", "Status": "ℹ️ Info"},
        {"Time": "09:30 AM", "Agent": "Evolution", "Action": "Optimized prompt template", "Status": "✅ Success"}
    ]
    st.dataframe(activity_data, use_container_width=True, hide_index=True)

elif page == "Configuration":
    st.subheader("System Configuration")
    
    with st.container():
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.markdown("### 🧠 Model Parameters")
            model_id = st.text_input("Primary Model ID", value=config_manager.get("model_id", "us.anthropic.claude-3-5-sonnet"))
            
            c1, c2 = st.columns(2)
            with c1:
                temperature = st.text_input("Temperature", value=config_manager.get("temperature", "0.1"))
            with c2:
                top_p = st.text_input("Top P", value=config_manager.get("top_p", "0.92"))
                
            max_tokens = st.text_input("Max Tokens", value=config_manager.get("max_tokens", "2048"))
            
        with col2:
            st.markdown("### 💾 Storage & Observability")
            platform = st.selectbox("Telemetry Platform", options=["langsmith", "langfuse", "mlflow"], index=["langsmith", "langfuse", "mlflow"].index(config_manager.get("platform", "langsmith")))
            
            st.markdown("<br>", unsafe_allow_html=True)
            memory_enabled = st.toggle("Enable AgentCore Memory", value=config_manager.get("memory_enabled", True))
            
            if memory_enabled:
                memory_name = st.text_input("Memory Store Name", value=config_manager.get("memory_name", "OmniAgentMemory"))
                memory_region = st.text_input("AWS Region", value=config_manager.get("memory_region", "us-west-2"))
            else:
                memory_name = config_manager.get("memory_name", "OmniAgentMemory")
                memory_region = config_manager.get("memory_region", "us-west-2")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Apply Changes", use_container_width=True):
            with st.spinner("Saving configuration..."):
                time.sleep(0.5)
                config_manager.set("model_id", model_id)
                config_manager.set("temperature", temperature)
                config_manager.set("max_tokens", max_tokens)
                config_manager.set("top_p", top_p)
                config_manager.set("platform", platform)
                config_manager.set("memory_enabled", memory_enabled)
                config_manager.set("memory_name", memory_name)
                config_manager.set("memory_region", memory_region)
                st.success("Changes deployed successfully.")

elif page == "API Keys":
    st.subheader("Credential Management")
    st.markdown("<p style='color: #8b949e;'>Securely manage your API keys for telemetry and model access. Keys are encrypted at rest.</p>", unsafe_allow_html=True)
    
    col_list, col_add = st.columns([1.5, 1], gap="large")
    
    with col_list:
        st.markdown("### 🔐 Active Credentials")
        stored_keys = config_manager.list_api_keys()
        
        if stored_keys:
            for key in stored_keys:
                with st.container():
                    kc1, kc2 = st.columns([3, 1])
                    with kc1:
                        st.markdown(f"**{key.upper()}**<br><code style='color: #8b949e;'>••••••••••••••••{key[-4:]}</code>", unsafe_allow_html=True)
                    with kc2:
                        st.markdown('<div class="btn-delete">', unsafe_allow_html=True)
                        if st.button("Revoke", key=f"del_{key}", use_container_width=True):
                            config_manager.delete_api_key(key)
                            st.rerun()
                        st.markdown('</div>', unsafe_allow_html=True)
                    st.divider()
        else:
            st.info("No credentials stored.")

    with col_add:
        st.markdown("### ➕ Register Key")
        new_platform = st.selectbox("Service Provider", ["LangSmith", "Langfuse", "AWS", "OpenAI", "Anthropic"])
        new_key = st.text_input("Secret Key", type="password", placeholder="sk-...")
        
        if st.button("Store Credential", use_container_width=True):
            if new_key:
                config_manager.set_api_key(new_platform.lower(), new_key)
                st.success("Credential registered.")
                time.sleep(0.5)
                st.rerun()
            else:
                st.error("Secret Key cannot be empty.")

elif page == "Analytics":
    st.subheader("Telemetry & Traces")
    st.line_chart({"Tokens/sec": [120, 134, 115, 145, 160, 155, 170]})
    st.markdown("""
        <div style="background: rgba(88, 166, 255, 0.1); border: 1px solid rgba(88, 166, 255, 0.2); padding: 20px; border-radius: 8px;">
            <h4 style="color: #58a6ff; margin-top: 0;">Trace Integration Active</h4>
            <p style="color: #c9d1d9; margin-bottom: 0;">Full telemetry is being piped directly to your selected observability platform. Advanced trace inspection will be available natively in a future release.</p>
        </div>
    """, unsafe_allow_html=True)
