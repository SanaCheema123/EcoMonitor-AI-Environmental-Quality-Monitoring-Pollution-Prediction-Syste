import streamlit as st, plotly.express as px
from components.data_loader import load_data
def show():
    st.markdown("## Environmental Analytics"); df=load_data()
    if df.empty: st.warning("Dataset not available."); return
    num=df.select_dtypes(include="number").columns.tolist()
    if len(num)>1: st.plotly_chart(px.imshow(df[num].corr(),text_auto=".2f",aspect="auto",title="Correlation Heatmap"),width="stretch")
    st.plotly_chart(px.scatter(df,x="pm2_5",y="aqi",color="pollution_category",title="PM2.5 vs AQI"),width="stretch")
