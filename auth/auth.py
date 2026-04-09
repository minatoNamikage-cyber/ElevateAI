from fastapi import APIRouter, HTTPException
from database.db import users
from passlib.context import CryptContext
from jose import jwt
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = "prepgrid_secret"
ALGORITHM = "HS256"


# Register
@router.post("/register")
def register(user: dict):

    # check if user exists
    existing = users.find_one({"email": user["email"]})

    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_password = pwd_context.hash(user["password"])

    users.insert_one({
        "name": user["name"],
        "email": user["email"],
        "password": hashed_password
    })

    return {"message": "User Registered Successfully"}


# Login
@router.post("/login")
def login(user: dict):

    db_user = users.find_one({"email": user["email"]})

    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    if not pwd_context.verify(user["password"], db_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid password")

    token = jwt.encode(
        {"email": user["email"]},
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "token": token,
        "message": "Login successful"
    }