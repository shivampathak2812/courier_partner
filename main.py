from fastapi import FastAPI
from sqlalchemy import create_engine, Column, String, Boolean, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from fastapi.middleware.cors import CORSMiddleware

# create app
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# database file
DATABASE_URL = "sqlite:///database.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine)

Base = declarative_base()

# ---------------- USERS TABLE ----------------
class User(Base):
    __tablename__ = "usertable"
    username = Column(String, primary_key=True)
    activate = Column(Boolean)

# ---------------- COURIER TABLE ----------------
class Courier(Base):
    __tablename__ = "courierweightprice"
    id = Column(Integer, primary_key=True)
    courierpartner = Column(String)
    weight = Column(Integer)
    price = Column(Integer)

Base.metadata.create_all(engine)

# ---------------- CHECK USER ACTIVE ----------------
@app.get("/checkuseractive")
def check_user_active(username: str):
    db = Session()
    user = db.query(User).filter(User.username == username).first()
    db.close()

    if user is None:
        return {"message": "User not found"}

    return {
        "username": username,
        "active": user.activate
    }

# ---------------- COURIER PARTNER ----------------
@app.get("/courierpartner")
def courier_partner(username: str, weight: int, price:int):
    db = Session()

    user = db.query(User).filter(User.username == username).first()
    if user is None:
        db.close()
        return {"message": "User not found"}

    if user.activate == False:
        db.close()
        return {"message": "User is not active"}

    couriers = (
        db.query(Courier)
        .filter(Courier.weight == weight,
                Courier.price <= price)
        .order_by(Courier.price)
        .all()
    )

    if not couriers:
        db.close()
        return {"message": "No courier available for given weight and price"}

    db.close()

    result = []
    for c in couriers:
        result.append({
            "courierpartner": c.courierpartner,
            "weight": c.weight,
            "price": c.price
        })

    return result
