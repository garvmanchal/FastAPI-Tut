
from fastapi import APIRouter,Depends
from models.schemas import UserLogin , UserCreate
from sqlalchemy.orm import Session
from db.db_model import User
from db.database import get_db

# User :  SQLAlchemy model class
# user :  Data received from the API request

router = APIRouter()

# Register Model
@router.post("/register")
def register(user : UserCreate , db : Session =Depends(get_db) ):
        new_user = User(
            name = user.name,
            email = user.email,
            password = user.password
        )


        db.add(new_user)
        db.commit()
        db.refresh(new_user )

        return {
                "message": "User Registered Successfully",
            "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
  } 


@router.post("/login")
def login(user: UserLogin , db: Session = Depends(get_db)):

    # search for the user in the db
    db_user = db.query(User).filter(User.email == user.email).first()

    # User not found
    if db_user is None :
          return{
                "message" : "No User found !!"
          }   

    # check password 
    if db_user.password != user.password :
          return {
                "message" : "Incorrect Password"

          }

    # Login successfully
    return{
          "message" : f"{db_user.name} logged in successfully"
    }
    