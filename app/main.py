from fastapi import FastAPI
from app.db.mongo import db
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.exercises import router as exercises_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(exercises_router)

@app.get("/")
async def root():
    return {"message": "Server is running ✅. Open /docs"}

@app.get("/health")
async def health():
    await db.command("ping")
    return {"ok": True, "mongo": "connected"}