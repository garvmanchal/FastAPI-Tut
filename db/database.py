from sqlalchemy.orm import sessionmaker,declarative_base 
from sqlalchemy import create_engine 
from core.config import setting



engine =  create_engine(setting.database_url)
session = sessionmaker(autocommit = False, autoflush = False , bind = engine)


Base = declarative_base()


def get_db():
    db = session()
    try :
        yield db
    finally :
        db.close()

