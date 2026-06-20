from pathlib import Path
import joblib, pandas as pd
ROOT=Path(__file__).resolve().parents[1]
CLASS_MODEL=ROOT/"models"/"best_pollution_classifier.pkl"; REG_MODEL=ROOT/"models"/"best_aqi_regressor.pkl"
def predict_pollution(input_data):
    if not CLASS_MODEL.exists() or not REG_MODEL.exists(): raise FileNotFoundError("Models not found. Run: py src/train_model.py")
    clf=joblib.load(CLASS_MODEL); reg=joblib.load(REG_MODEL); df=pd.DataFrame([input_data])
    cat=str(clf.predict(df)[0]); aqi=float(reg.predict(df)[0])
    return {"pollution_category":cat,"predicted_aqi":round(max(0,min(500,aqi)),2),"confidence":round(float(clf.predict_proba(df)[0].max())*100,2) if hasattr(clf,"predict_proba") else None}
