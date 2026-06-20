import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
sys.path.append(str(Path(__file__).resolve().parent))

from pages import dashboard, pollution_prediction, environmental_monitoring, analytics, gis_visualization, ml_analytics, reports, about

st.set_page_config(page_title="EcoMonitor AI", page_icon="🌍", layout="wide")

css_path = Path(__file__).resolve().parent / "assets" / "style.css"
st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

with st.sidebar:
    st.markdown("""
    <div class="side-brand">
        <div class="brand-logo">🌿</div>
        <div>
            <h2>EcoMonitor AI</h2>
            <p>Environmental Intelligence</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    pages = {
        "Dashboard": "🏠",
        "Pollution Prediction": "🌫️",
        "Environmental Monitoring": "🎯",
        "Analytics": "📊",
        "GIS Visualization": "🌍",
        "ML Analytics": "📈",
        "Reports": "📄",
        "About Project": "⚙️",
    }

    for name, icon in pages.items():
        if st.button(f"{icon}  {name}", key=name, use_container_width=True):
            st.session_state.page = name
            st.rerun()

    st.markdown("""
    <div class="aqi-card">
        <h4>Air Quality Status</h4>
        <div class="aqi-circle">
            <h1>105</h1>
            <p>AQI</p>
            <b>Moderate</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="top-header">
    <div>
        <h3>Welcome back, Eco Admin 👋</h3>
        <p>Here’s what’s happening with your environment today.</p>
    </div>
    <input placeholder="Search locations, stations, pollutants..." />
</div>
""", unsafe_allow_html=True)

page = st.session_state.page

if page == "Dashboard":
    dashboard.show()
elif page == "Pollution Prediction":
    pollution_prediction.show()
elif page == "Environmental Monitoring":
    environmental_monitoring.show()
elif page == "Analytics":
    analytics.show()
elif page == "GIS Visualization":
    gis_visualization.show()
elif page == "ML Analytics":
    ml_analytics.show()
elif page == "Reports":
    reports.show()
else:
    about.show()