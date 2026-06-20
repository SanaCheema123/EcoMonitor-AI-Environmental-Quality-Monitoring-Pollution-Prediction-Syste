from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW_PATH=ROOT/"data"/"raw"/"air_quality.csv"
def main(n=1600, seed=42):
    np.random.seed(seed)
    locations=["Industrial Zone","Urban Center","Residential Area","Highway Side","Suburban Park","Commercial District"]
    pm25=np.random.gamma(2.2,18,n); pm10=pm25+np.random.gamma(2,24,n)
    no2=np.random.gamma(2,16,n); so2=np.random.gamma(1.7,8,n)
    co=np.random.uniform(.2,5.2,n); o3=np.random.gamma(2,18,n)
    aqi=np.clip(pm25*.72+pm10*.28+no2*.32+so2*.45+co*9.5+o3*.25+np.random.normal(0,8,n),5,500)
    df=pd.DataFrame({
        "location":np.random.choice(locations,n),
        "latitude":np.round(np.random.uniform(24,35,n),5),
        "longitude":np.round(np.random.uniform(67,75,n),5),
        "temperature":np.round(np.random.uniform(8,42,n),2),
        "humidity":np.round(np.random.uniform(20,95,n),2),
        "pm2_5":np.round(pm25,2),"pm10":np.round(pm10,2),"no2":np.round(no2,2),
        "so2":np.round(so2,2),"co":np.round(co,2),"o3":np.round(o3,2),"aqi":np.round(aqi,2)})
    df["pollution_category"]=pd.cut(df["aqi"],[-1,50,100,200,501],labels=["Good","Moderate","Poor","Hazardous"]).astype(str)
    RAW_PATH.parent.mkdir(parents=True,exist_ok=True); df.to_csv(RAW_PATH,index=False)
    print(f"Sample dataset saved: {RAW_PATH}")
if __name__=="__main__": main()
