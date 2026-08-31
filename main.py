from fastapi import FastAPI
from db.products import router as product_router  
from routers.user import router as router_user
from routers.order import router as router_order
from db.database import session, engine
from db.db_model import Base


app = FastAPI(title = "THIS IS MY FASTAPI TUTORIAL")

@app.get("/")
def greet():
    return "Welcome to my Website"


# for registeration of the user
app.include_router(router_user)

# for fetching and adding product from the products
app.include_router(product_router)

# for creating an order 
app.include_router(router_order)

# database setup

Base.metadata.create_all(bind = engine)


