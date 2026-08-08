from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session

from db.database import get_db 
from db.db_model import Product, Order
from models.schemas import OrderCreate   

router = APIRouter()

@router.post("/order")
def create_order(order : OrderCreate, db:Session = Depends(get_db)):

   product = db.query(Product).filter(Product.name == order.name).first()

   if product is None :
      return{
         "message": "Product not found !!"
      }

   if product.quantity < order.quantity:
      return{
         "message" : "Not enough stock available"

      }

   total_price = product.price * order.quantity

   new_order = Order(
      name = product.name,
      quantity = product.quantity,
      total_price = total_price

   )

   product.quantity -= order.quantity

   db.add(new_order)
   db.commit()
   db.refresh(new_order)


   return{
      "message" : "Order Created Successfully !!"
   }



