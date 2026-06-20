import streamlit as st, plotly.express as px
from components.data_loader import load_data
def show():
    st.markdown("## Environmental Monitoring"); df=load_data()
    if df.empty: st.warning("Dataset not available."); return
    pol=[c for c in ["pm2_5","pm10","no2","so2","co","o3"] if c in df.columns]
    selected=st.selectbox("Select Pollutant",pol)
    st.plotly_chart(px.histogram(df,x=selected,color="pollution_category",nbins=35,title=f"{selected.upper()} Distribution"),width="stretch")
    st.plotly_chart(px.box(df,x="pollution_category",y="aqi",color="pollution_category",title="AQI by Pollution Category"),width="stretch")
