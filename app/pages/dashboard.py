import streamlit as st
import plotly.express as px
from components.data_loader import load_data, load_metadata


def metric_card(icon, title, value, sub, color):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon" style="background:{color};">{icon}</div>
            <div>
                <p>{title}</p>
                <h2>{value}</h2>
                <span>{sub}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show():
    df = load_data()
    meta = load_metadata()

    if df.empty:
        st.warning("Dataset not found. Run: py src/generate_sample_data.py and py src/train_model.py")
        return

    avg_aqi = f"{df['aqi'].mean():.2f}"
    accuracy = f"{meta.get('classification_accuracy', 0) * 100:.2f}%"
    r2 = f"{meta.get('regression_r2', 0) * 100:.2f}%"

    st.markdown(
        """
        <div class="eco-hero">
            <div>
                <h1>Environmental Quality Monitoring</h1>
                <h3>AI-Powered Pollution Prediction & Environmental Analysis</h3>
                <p>Monitor pollution levels, predict AQI, identify environmental risks, and support sustainable decisions.</p>
            </div>
            <div class="hero-art">🌍🧪🌱</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        metric_card("🗃️", "Total Records", f"{len(df):,}", "Sensor samples", "#ccfbf1")
    with c2:
        metric_card("📍", "Locations", df["location"].nunique(), "Monitoring sites", "#dcfce7")
    with c3:
        metric_card("🌫️", "Average AQI", avg_aqi, "Pollution score", "#fef3c7")
    with c4:
        metric_card("🧠", "ML Accuracy", accuracy, "Classifier Model", "#f3e8ff")
    with c5:
        metric_card("📈", "AQI R² Score", r2, "Regressor Model", "#dbeafe")

    st.markdown("<br>", unsafe_allow_html=True)

    left, middle, right = st.columns([1.1, 1.1, 1.35])

    with left:
        st.markdown('<div class="chart-card"><h3>Pollution Category Distribution</h3>', unsafe_allow_html=True)

        counts = df["pollution_category"].value_counts().reset_index()
        counts.columns = ["Pollution Category", "Records"]

        fig = px.pie(
            counts,
            names="Pollution Category",
            values="Records",
            hole=0.55,
            color="Pollution Category",
            color_discrete_map={
                "Good": "#22c55e",
                "Moderate": "#f59e0b",
                "Poor": "#ef4444",
                "Hazardous": "#7f1d1d"
            }
        )

        fig.update_layout(height=315, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)

    with middle:
        st.markdown('<div class="chart-card"><h3>Average Pollutant Levels</h3>', unsafe_allow_html=True)

        pollutants = [c for c in ["pm2_5", "pm10", "no2", "so2", "co", "o3"] if c in df.columns]
        values = [df[c].mean() for c in pollutants]

        fig = px.bar(
            x=[p.upper() for p in pollutants],
            y=values,
            text=[round(v, 2) for v in values],
            labels={"x": "Pollutant", "y": "Mean Level"}
        )

        fig.update_traces(marker_color="#14b8a6", textposition="outside")
        fig.update_layout(height=315, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="chart-card">
                <h3>Pollution Hotspot Map</h3>
                <div class="eco-map">
                    <div class="eco-grid"></div>
                    <div class="map-pin" style="left:25%; top:35%;">📍</div>
                    <div class="map-pin" style="left:48%; top:58%;">📍</div>
                    <div class="map-pin" style="left:72%; top:28%;">📍</div>
                    <div class="map-pin" style="left:62%; top:48%;">📍</div>
                    <div class="map-legend">
                        <b>AQI Zones</b><br>
                        🟢 Good<br>
                        🟡 Moderate<br>
                        🔴 Poor<br>
                        🟤 Hazardous
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="table-card">', unsafe_allow_html=True)
    st.markdown("### Dataset Preview")

    show_cols = [
        c for c in [
            "location", "temperature", "humidity", "pm2_5", "pm10",
            "no2", "so2", "co", "o3", "aqi", "pollution_category"
        ]
        if c in df.columns
    ]

    st.dataframe(df[show_cols].head(10), width="stretch", hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)