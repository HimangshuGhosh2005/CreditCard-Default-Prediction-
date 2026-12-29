import pandas as pd
from xgboost import XGBClassifier
import joblib

from statistics import mode
from datetime import datetime

from crud import get_user, get_transaction
from fastapi import HTTPException


rf_model = joblib.load("rf_model.joblib") #RandomForest Model

xgb_model = XGBClassifier()
xgb_model.load_model("xgb_model.json")   #XGBoost Model

lr_model = joblib.load("lr_model.joblib") #Logistic Regression Model



def predict(account_no:int):
   try:
        transaction=get_transaction(account_no=account_no)
        user=get_user(account_no=account_no)
    
        age=int(datetime.now().strftime("%Y"))-int(user["dob"][-4:])

    

        data={'LIMIT_BAL':user["balance_limit"], 'AGE':age, 'PAY_0':transaction["payment_due_month"], 'BILL_AMT1':transaction["current_balance"], 'Total_bill':transaction["total_bill"], 'Total_pay':transaction["total_payment"],
            'Outstanding':transaction[ "total_outstanding"]}
        dt=pd.DataFrame(data,index=[0])

        rf_th=.44
        xgb_th=.46
        lr_th=0.48


        pred_xgb = xgb_model.predict_proba(dt)[0][1]
        pred_rf = rf_model.predict_proba(dt)[0][1]
        pred_lr = lr_model.predict_proba(dt)[0][1]
        rfp=(pred_rf>=rf_th).astype(int)
        xgbp=(pred_xgb>=xgb_th).astype(int)
        lrp=(pred_lr>=lr_th).astype(int)
        m = mode([rfp, xgbp,lrp])


        result = {
            "RandomForest": {
                "Prediction": round(float(pred_rf), 2),
                "Default": float(rfp)
            },
            "XGBoost": {
                "Prediction": round(float(pred_xgb), 2),
                "Default": float(xgbp)
            },
            "Logistic Regression": {
                "Prediction": round(float(pred_lr), 2),
                "Default": float(lrp)
            },
            "Final Verdict": "DEFAULT" if m == 1 else "NOT DEFAULT"
        }

        return {"features":data, "result":result}
   except:
        raise HTTPException(status_code=400,detail=f"error occured") 
           
