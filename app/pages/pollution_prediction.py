import streamlit as st
from src.predict import predict_pollution
def show():
    st.markdown("## Pollution Prediction")
    c1,c2,c3=st.columns(3)
    with c1:
        location=st.selectbox("Location",["Industrial Zone","Urban Center","Residential Area","Highway Side","Suburban Park","Commercial District"])
        temperature=st.number_input("Temperature",value=28.0); humidity=st.number_input("Humidity",value=62.0)
    with c2:
        pm2_5=st.number_input("PM2.5",value=45.0); pm10=st.number_input("PM10",value=85.0); no2=st.number_input("NO2",value=32.0)
    with c3:
        so2=st.number_input("SO2",value=12.0); co=st.number_input("CO",value=1.4); o3=st.number_input("O3",value=28.0)
    data={"location":location,"latitude":30.0,"longitude":70.0,"temperature":temperature,"humidity":humidity,"pm2_5":pm2_5,"pm10":pm10,"no2":no2,"so2":so2,"co":co,"o3":o3}
    if st.button("Predict Pollution"):
        try:
            r=predict_pollution(data); st.success(f"Pollution Category: {r['pollution_category']}"); st.info(f"Predicted AQI: {r['predicted_aqi']} | Confidence: {r['confidence']}%")
        except Exception as e: st.error(str(e))
