from fastapi import FastAPI
from fastapi import HTTPException
from pydantic_models import UserBase, Transactionbase


from crud import create_user, get_user, update_user, delete_user,search_accountlist,get_transaction,get_transaction_history,update_transaction
from model_predict import predict

from datetime import datetime 


app=FastAPI()

@app.get("/")
def getuser():
    return {"message":"Welcome to the User Management API"}

# add new user route
@app.post("/adduser/")
def readuser(user:dict):
 user=UserBase(**user)
 user.dob=datetime.strptime(user.dob, "%d-%m-%Y").strftime("%Y-%m-%d")
 acknowledgement=create_user(user.account_no,user.name,user.dob,user.balance_limit)
 return acknowledgement

# get user details route
@app.get("/accountnolist/{account_no}")
def get__list(account_no: int):
    account_list=search_accountlist(account_no)
    return account_list

# get user details route
@app.get("/getuser/{account_no}")
def getuser(account_no:int):
    user=get_user(account_no)
    return user

# update user details route
@app.put("/updateuser/")
def updateuser(user:dict):   
    user=UserBase(**user)
    user.dob=datetime.strptime(user.dob, "%d-%m-%Y").strftime("%Y-%m-%d")
    acknowledgement=update_user(user.account_no,user.name,user.dob,user.balance_limit)
    return acknowledgement

# delete user details route
@app.delete("/deleteuser/{account_no}")
def deleteuser(account_no:int):
    acknowledgement=delete_user(account_no)
    return acknowledgement

# get transaction details route
@app.get("/gettransaction/{account_no}")
def gettransaction(account_no:int):
    transaction=get_transaction(account_no)
    return transaction

# get transaction history route
@app.get("/gettransactionhistory/{account_no}")
def gettransactionhistory(account_no:int):
    transaction_history=get_transaction_history(account_no)
    return transaction_history

# update transaction
@app.put("/updatetransaction/")
def updatetransaction(data:dict):
    tr=Transactionbase(**data)
    acknowledgement=update_transaction(account_no=tr.account_no,current_balance=tr.current_balance,current_payment=tr.current_payment)
    return gettransactionhistory(account_no=tr.account_no)

# model prediction route
@app.get("/prediction/{account_no}")
def pred(account_no:int):
    pr=predict(account_no=account_no)
    return pr
