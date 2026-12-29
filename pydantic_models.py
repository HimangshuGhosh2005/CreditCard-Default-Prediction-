from pydantic import BaseModel,field_validator, ValidationInfo
from fastapi import HTTPException
from crud import get_user

from datetime import datetime
import time

class UserBase(BaseModel):
    account_no:int
    name :str
    dob :str
    balance_limit :int


    @field_validator('balance_limit')
    @classmethod
    def check_balance(cls,balance):
        if balance<10000:
            raise HTTPException(
            status_code=400,
            detail="balance_limit must be 10000 or above"
        )
        return balance

    @field_validator('dob')
    @classmethod    
    def check_dob(cls,dob):
        try:

            if datetime.strptime(dob, '%d-%m-%Y'):
               t=int(time.strftime("%Y"))-21
               if int(dob[-4:])>t:
                   raise HTTPException(
                               status_code=400,
                               detail=f"Year of birth must be {t} or less"
                           )
        except ValueError:
            raise HTTPException(
            status_code=400,
            detail="dob must be in the format DD-MM-YYYY"
        )
        return dob

class Transactionbase(BaseModel):
    account_no:int
    current_balance:int
    current_payment:int

    @field_validator('current_balance')
    @classmethod
    def check_balance(cls,current_balance,info: ValidationInfo):
            user=get_user(account_no=info.data.get("account_no"))
            if current_balance>user["balance_limit"]:
                raise HTTPException(
                status_code=400,
                detail=f"balance_limit must be {user["balance_limit"]} or less "
            )
            return current_balance