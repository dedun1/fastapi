from bson import ObjectId
from fastapi import HTTPException
from databases.db import user_collection
from models.users import UserIn, UserOut, UserDB

async def create_user(user: UserIn) -> UserOut:
    to_insert = UserDB(
        id=str(ObjectId()),
        name=user.name,
        age=user.age,
        email=user.email
    )
    result = await user_collection.insert_one(to_insert.model_dump())
    return UserOut(
        id=str(result.inserted_id),
        name=to_insert.name,
        age=to_insert.age,
        email=to_insert.email
    )

async def find_user(user_id: str) -> UserOut:
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID format")
    user = await user_collection.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserOut(
        id=str(user["_id"]),
        name=user["name"],
        age=user["age"],
        email=user["email"]
    )

async def modify_user(user_id: str, user: UserIn) -> dict:
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID format")
    update_doc = UserDB(
        id=user_id,
        name=user.name,
        age=user.age,
        email=user.email
    )
    result = await user_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_doc.model_dump()}
    )
    if result.modified_count:
        return {"message": f"User {user_id} updated to {user.name}"}
    raise HTTPException(status_code=404, detail="User not found")

async def remove_user(user_id: str) -> dict:
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID format")
    result = await user_collection.delete_one({"_id": ObjectId(user_id)})
    if result.deleted_count:
        return {"message": f"User {user_id} deleted"}
    raise HTTPException(status_code=404, detail="User not found")
