from pydantic import BaseModel,EmailStr


class UserCreate(BaseModel):
    name : str 
    email : EmailStr
    password : str 
    

class UserLogin(BaseModel):
    email : EmailStr
    password : str


class UserOut(BaseModel):
    id : int
    name : str
    email : EmailStr


class ProductCreate(BaseModel):
    name : str
    quantity : int
    price : float 
    shop_id : int

    
class OrderCreate(BaseModel):
    name : str
    quantity : int
    
