from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW_PATH=ROOT/"data"/"raw"/"air_quality.csv"
PROCESSED_PATH=ROOT/"data"/"processed"/"processed_air_quality.csv"
def load_dataset(path=RAW_PATH):
    path=Path(path)
    if not path.exists():
        from generate_sample_data import main
        main()
    return pd.read_csv(path)
def clean_dataset(df):
    df=df.copy()
    df.columns=[c.strip().lower().replace(" ","_").replace(".","_") for c in df.columns]
    df=df.drop_duplicates()
    for col in df.columns:
        conv=pd.to_numeric(df[col],errors="coerce")
        if conv.notna().sum()>len(df)*0.70:
            df[col]=conv.fillna(conv.median())
        else:
            df[col]=df[col].astype(str)
            mode=df[col].mode()
            df[col]=df[col].replace("nan",mode.iloc[0] if not mode.empty else "Unknown")
    return df
def ensure_targets(df):
    df=df.copy()
    if "aqi" not in df.columns:
        numeric=df.select_dtypes(include="number")
        df["aqi"]=(numeric.apply(lambda s:(s-s.min())/(s.max()-s.min()+1e-9)).mean(axis=1)*300).round(2)
    if "pollution_category" not in df.columns:
        df["pollution_category"]=pd.cut(df["aqi"],[-1,50,100,200,501],labels=["Good","Moderate","Poor","Hazardous"]).astype(str)
    return df
def preprocess(path=RAW_PATH):
    df=ensure_targets(clean_dataset(load_dataset(path)))
    PROCESSED_PATH.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(PROCESSED_PATH,index=False)
    return df
if __name__=="__main__":
    preprocess(); print(f"Processed data saved: {PROCESSED_PATH}")
