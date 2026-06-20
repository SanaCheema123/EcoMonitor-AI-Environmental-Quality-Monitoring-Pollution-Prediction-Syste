import streamlit as st, plotly.express as px
from components.data_loader import load_data
def show():
    st.markdown("## GIS Pollution Visualization"); df=load_data()
    if df.empty: st.warning("Dataset not available."); return
    fig=px.scatter_map(df,lat="latitude",lon="longitude",color="pollution_category",size="aqi",zoom=5,height=560,title="AQI Hotspot Map")
    st.plotly_chart(fig,width="stretch")
