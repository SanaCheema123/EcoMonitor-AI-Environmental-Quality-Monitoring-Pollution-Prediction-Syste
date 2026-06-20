from pathlib import Path
import json, joblib, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix,r2_score,mean_absolute_error,mean_squared_error
from data_preprocessing import preprocess
ROOT=Path(__file__).resolve().parents[1]; MODELS=ROOT/"models"; OUTPUTS=ROOT/"outputs"
CLASS_TARGET="pollution_category"; REG_TARGET="aqi"
def build_preprocessor(X):
    return ColumnTransformer([("num",StandardScaler(),X.select_dtypes(include="number").columns.tolist()),("cat",OneHotEncoder(handle_unknown="ignore"),X.select_dtypes(exclude="number").columns.tolist())])
def train():
    df=preprocess(); X=df.drop(columns=[CLASS_TARGET,REG_TARGET]); yc=df[CLASS_TARGET]; yr=df[REG_TARGET]
    strat=yc if yc.value_counts().min()>=2 else None
    Xtr,Xte,yctr,ycte,yrtr,yrte=train_test_split(X,yc,yr,test_size=.2,random_state=42,stratify=strat)
    pre=build_preprocessor(X); labels=sorted(yc.unique())
    best_acc=-1; best_clf=None; best_name=""; best_cm=None; class_results=[]
    for name,model in {"Random Forest Classifier":RandomForestClassifier(n_estimators=180,random_state=42),"Decision Tree Classifier":DecisionTreeClassifier(random_state=42)}.items():
        pipe=Pipeline([("preprocessor",pre),("model",model)]); pipe.fit(Xtr,yctr); pred=pipe.predict(Xte)
        acc=accuracy_score(ycte,pred)
        class_results.append({"Model":name,"Accuracy":acc,"Precision":precision_score(ycte,pred,average="weighted",zero_division=0),"Recall":recall_score(ycte,pred,average="weighted",zero_division=0),"F1 Score":f1_score(ycte,pred,average="weighted",zero_division=0)})
        if acc>best_acc: best_acc=acc; best_clf=pipe; best_name=name; best_cm=confusion_matrix(ycte,pred,labels=labels)
    best_r2=-999; best_reg=None; best_reg_name=""; reg_results=[]
    for name,model in {"Random Forest Regressor":RandomForestRegressor(n_estimators=180,random_state=42),"Decision Tree Regressor":DecisionTreeRegressor(random_state=42)}.items():
        pipe=Pipeline([("preprocessor",pre),("model",model)]); pipe.fit(Xtr,yrtr); pred=pipe.predict(Xte)
        r2=r2_score(yrte,pred)
        reg_results.append({"Model":name,"R2 Score":r2,"MAE":mean_absolute_error(yrte,pred),"RMSE":mean_squared_error(yrte,pred)**0.5})
        if r2>best_r2: best_r2=r2; best_reg=pipe; best_reg_name=name
    MODELS.mkdir(exist_ok=True); OUTPUTS.mkdir(exist_ok=True)
    joblib.dump(best_clf,MODELS/"best_pollution_classifier.pkl"); joblib.dump(best_reg,MODELS/"best_aqi_regressor.pkl")
    pd.DataFrame(class_results).to_csv(OUTPUTS/"classification_model_comparison.csv",index=False)
    pd.DataFrame(reg_results).to_csv(OUTPUTS/"regression_model_comparison.csv",index=False)
    pd.DataFrame(best_cm,index=labels,columns=labels).to_csv(OUTPUTS/"confusion_matrix.csv")
    (OUTPUTS/"training_metadata.json").write_text(json.dumps({"best_classifier":best_name,"classification_accuracy":round(float(best_acc),4),"best_regressor":best_reg_name,"regression_r2":round(float(best_r2),4),"feature_columns":X.columns.tolist()},indent=4),encoding="utf-8")
    print(f"Best classifier: {best_name} | Accuracy: {best_acc:.4f}"); print(f"Best regressor: {best_reg_name} | R2: {best_r2:.4f}")
if __name__=="__main__": train()
