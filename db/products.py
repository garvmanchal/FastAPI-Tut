from db.db_model import Product  # Sqlalchemy model
from  models.schemas import ProductCreate   # Pydantic schema
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session 
from db.database import get_db


router = APIRouter()

# Get all Product 
@router.get("/products")
def get_all_product(db: Session= Depends(get_db)):
    products = db.query(Product).all()
    return products


# ADD  Product
@router.post("/products")
def add_products(product : ProductCreate, db: Session = Depends(get_db)):

    new_product = Product(
        name = product.name,
        quantity = product.quantity,
        price = product.price,
        shop_id = product.shop_id
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)


    return new_product  


# Update Product
@router.put("/products/{id}")
def update_product(id : int, product : ProductCreate , db:Session = Depends(get_db)): 

    db_product = db.query(Product).filter(Product.id == id).first()

    if db_product is None :
        return {
            "message" : "Product not found"

        }

    db_product.name = product.name
    db_product.quantity = product.quantity
    db_product.price = product.price
    db_product.shop_id = product.shop_id

    db.commit()
    db.refresh(db_product)


    return {
        "message" : "Product Updated Successfully",
        "product" : db_product
    }


# delete product
@router.delete("/products/{id}")

def delete_product(id: int , db:Session = Depends(get_db)):  

    db_product = db.query(Product).filter(Product.id == id).first()

    if db_product is None:
        return {
            "message" : "Product not found !!"

        }

    db.delete(db_product)
    db.commit()

    return{
        "message" : "Product deleted succesfully"

    }



           