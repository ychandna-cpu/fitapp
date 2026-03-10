from fastapi import APIRouter, HTTPException
from app.db.mongo import db
from app.models.user import UserCreate, UserLogin
from app.auth.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup")
async def signup(payload: UserCreate):
    existing = await db.users.find_one({"email": payload.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    user_doc = {
        "email": payload.email,
        "username": payload.username,
        "password_hash": hash_password(payload.password),
        "role": "user",
        "profile": {}
    }

    result = await db.users.insert_one(user_doc)

    token = create_access_token({"sub": str(result.inserted_id)})
    return {"token": token}

@router.post("/login")
async def login(payload: UserLogin):
    user = await db.users.find_one({"email": payload.email})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token({"sub": str(user["_id"])})
    return {"token": token}