from sqlalchemy import Column,Integer, String,DateTime, ForeignKey
from database import Base,engine

# creatin a table with user details 
class User(Base):
    __tablename__ = "user"
    account_no = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    dob = Column(DateTime, nullable=False)
    balance_limit = Column(Integer, nullable=False)


class Transaction(Base):
    __tablename__ = "transaction"
    account_no = Column(Integer,ForeignKey("user.account_no", ondelete="CASCADE"),nullable=False,primary_key=True)
    current_balance = Column(Integer, nullable=False)
    total_payment = Column(Integer, nullable=False)
    total_bill = Column(Integer, nullable=False)
    total_outstanding = Column(Integer, nullable=False)
    payment_due_month = Column(Integer, nullable=False)

class TransactionHistory(Base):
    __tablename__ = "transaction_history"
    id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(DateTime, nullable=False)
    account_no = Column(Integer,ForeignKey("user.account_no", ondelete="CASCADE"),nullable=False)
    current_balance = Column(Integer, nullable=False)
    current_payment = Column(Integer, nullable=False)
    due_payment = Column(Integer, nullable=False)
    interest = Column(Integer, nullable=False)
    total_due = Column(Integer, nullable=False)


Base.metadata.create_all(engine)

