from database import SessionLocal
from database_models import User, Transaction, TransactionHistory
from sqlalchemy import select
from fastapi import HTTPException

from datetime import datetime

 # Create a new user
def create_user(account_no: int, name: str, dob: str, balance_limit: int):
 with SessionLocal() as session:
    try:
        new_user = User(account_no=account_no, name=name, dob=dob, balance_limit=balance_limit)
        session.add(new_user)
        session.commit()
        # creating new transaction
        new_transaction = Transaction(account_no=account_no, current_balance=0, total_payment=0, total_bill=0, total_outstanding=0, payment_due_month=0)
        session.add(new_transaction)
        session.commit()
        return {"message": f"User with account number {account_no} added successfully."}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400,detail=f"error occured {e}")  


 # Read the user
def get_user(account_no: int):
 with SessionLocal() as session:
    user=session.execute(select(User).where(User.account_no==account_no)).scalar()
    if user:
        return {"account_no": user.account_no, "name": user.name, "dob": user.dob.strftime("%d-%m-%Y"), "balance_limit": user.balance_limit}
    else:
        raise HTTPException(status_code=400,detail=f"error occured") 
        

# Update the user
def update_user(account_no: int, name: str = None, dob: str = None, balance_limit: int = None):
 with SessionLocal() as session:
    try:
        user=session.execute(select(User).where(User.account_no==account_no)).scalars().first()
        if user:
            if name:
                user.name = name
            if dob:
                user.dob = dob
            if balance_limit is not None:
                user.balance_limit = balance_limit
            session.commit()
            return {"message": f"User with account number {account_no} updated successfully."}
        else:
           raise HTTPException(status_code=400,detail=f"all the fields are required")
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400,detail=f"error occured {e}")  
            


# Delete the user
def delete_user(account_no: int):
    with SessionLocal() as session:
        try:
            user=session.execute(select(User).where(User.account_no==account_no)).scalars().first()
            if user:
                session.delete(user)
                session.commit()
                return {"message": f"User with account number {account_no} deleted successfully."}
            else:
                raise HTTPException(status_code=400,detail=f"User with account number {account_no} not found.")
        except Exception as e:
            raise HTTPException(status_code=400,detail=f"error occured {e}")  
                           



# account number list
def search_accountlist(account_no: int):
    with SessionLocal() as session:
        try:
            from sqlalchemy import cast, String
            users = session.execute(select(User.account_no).where(cast(User.account_no, String).like(f"{account_no}%"))).scalars().all()
            u=[]
            if users:
             for user in users:
                u.append(user)   
             return {"accounts": u}
            else:
                raise HTTPException(status_code=400,detail=f"No accounts found starting with {account_no}.")
        except Exception as e:
            raise HTTPException(status_code=400,detail=f"error occured {e}")


# Read the transaction
def get_transaction(account_no: int):
 with SessionLocal() as session:
    transaction=session.execute(select(Transaction).where(Transaction.account_no==account_no)).scalar()
    if transaction:
        return {"account_no": transaction.account_no, "current_balance": transaction.current_balance, "total_payment": transaction.total_payment, "total_bill": transaction.total_bill, "total_outstanding": transaction.total_outstanding, "payment_due_month": transaction.payment_due_month}
    else:
        raise HTTPException(status_code=400,detail=f"error occured")  


# read the transaction history
def get_transaction_history(account_no: int):
    with SessionLocal() as session:
        transaction_history=session.execute(select(TransactionHistory).where(TransactionHistory.account_no==account_no)).scalars().all()
        if transaction_history:
            history=[]
            for transaction in transaction_history:
                history.append({"date": transaction.date.strftime("%d-%m-%Y"), "account_no": transaction.account_no, "current_balance": transaction.current_balance, "current_payment": transaction.current_payment, "due_payment": transaction.due_payment, "interest": transaction.interest, "total_due": transaction.total_due})
            return {"transaction_history": history}
        else:
            raise HTTPException(status_code=400,detail=f"error occured")

#update the transaction
def update_transaction(account_no: int, current_balance: int = None,current_payment: int = None):
   if current_balance is not None and current_payment is not None:
    with SessionLocal() as session:
        try:
            # creating new transaction history
            dtime=datetime.now()
            due=current_balance-current_payment
            due= due if due>0 else 0
            interest=due/10 if due>0 else 0
            total_due=due+interest
            new_transaction_history=TransactionHistory(date=dtime,account_no=account_no,current_balance=abs(current_balance),current_payment=abs(current_payment),due_payment=due,interest=interest,total_due=total_due)
            session.add(new_transaction_history)
            session.commit()                


            transaction_history=session.execute(select(TransactionHistory.total_due).where(TransactionHistory.account_no==account_no)).scalars().all()
            h=[]
            for history in transaction_history:
               h.append(history)
            transaction=session.execute(select(Transaction).where(Transaction.account_no==account_no)).scalars().first()
            if transaction:
                transaction.current_balance = current_balance
                transaction.total_payment += current_payment
                transaction.total_bill = transaction.total_bill+current_balance+interest
                transaction.total_outstanding = transaction.total_bill - transaction.total_payment

                totalout=transaction.total_outstanding
  
                if totalout<=0:
                   transaction.payment_due_month=0
                else:   
                    l=1
                    for i in range(l):
                        totalout=totalout-h[i]
                        if(totalout>0):
                            l+=1
                        else:
                           break
                    transaction.payment_due_month=l
                session.commit()
                return {"message": f"Transaction for account number {account_no} updated successfully."}
            else:
                raise HTTPException(status_code=400,detail=f"Transaction for account number {account_no} not found.")
        except Exception as e:
            session.rollback()
            raise HTTPException(status_code=400,detail=f"error occured {e}")
