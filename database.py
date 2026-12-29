from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# connecting the database
DATABASE_URL = "mysql+pymysql://root:HIMA2005@localhost:3306/test"
engine = create_engine(DATABASE_URL)

# creating The base class for the models
class Base(DeclarativeBase):
    pass

# creating the session
SessionLocal = sessionmaker(bind=engine)