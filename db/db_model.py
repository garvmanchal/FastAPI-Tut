from db.database import Base
from sqlalchemy import Column , Integer , String , Float 

class Product(Base):

    __tablename__ = "Product Table"

    id = Column(Integer , primary_key = True , index = True)
    name = Column(String, nullable = False)
    quantity = Column(Integer) 
    price = Column(Float)
    shop_id = Column(Integer)

class User(Base):
    __tablename__ = "Users"

    id = Column(Integer , primary_key= True ,index = True )
    name = Column(String, nullable = False)
    email = Column(String, unique=True, nullable= False, index = True)
    password = Column(String, nullable=False)


class Order(Base):

    __tablename__ = "Order Table"  

    id = Column(Integer, primary_key = True , index = True)
    name = Column(String, nullable = False)
    quantity = Column(Integer)
    total_price = Column(Float)

