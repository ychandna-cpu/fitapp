from fastapi import APIRouter, HTTPException
from bson import ObjectId
from app.db.mongo import db
from app.models.exercise import ExerciseCreate

router = APIRouter(prefix="/exercises", tags=["Exercises"])

@router.post("/")
async def create_exercise(exercise: ExerciseCreate):
    exercise_data = exercise.dict()
    result = await db.exercises.insert_one(exercise_data)
    return {
        "message": "Exercise created successfully",
        "id": str(result.inserted_id)
    }

@router.get("/")
async def get_exercises():
    exercises = []
    async for exercise in db.exercises.find():
        exercises.append({
            "id": str(exercise["_id"]),
            "name": exercise["name"],
            "muscle_group": exercise["muscle_group"],
            "equipment": exercise["equipment"],
            "difficulty": exercise["difficulty"]
        })
    return exercises

@router.put("/{exercise_id}")
async def update_exercise(exercise_id: str, updated_data: ExerciseCreate):
    result = await db.exercises.update_one(
        {"_id": ObjectId(exercise_id)},
        {"$set": updated_data.dict()}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Exercise not found")

    return {"message": "Exercise updated successfully"}

@router.delete("/{exercise_id}")
async def delete_exercise(exercise_id: str):
    result = await db.exercises.delete_one({"_id": ObjectId(exercise_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Exercise not found")

    return {"message": "Exercise deleted successfully"}