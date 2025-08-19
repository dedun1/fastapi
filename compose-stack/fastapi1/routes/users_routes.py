from fastapi import APIRouter
from models.users import UserIn, UserOut
from controllers.user_repository import create_user, find_user, modify_user, remove_user

router = APIRouter()

@router.post("/users", response_model=UserOut)
async def add_user(user: UserIn):
    return await create_user(user)

@router.get("/users/{user_id}", response_model=UserOut)
async def get_user(user_id: str):
    return await find_user(user_id)

@router.put("/users/{user_id}")
async def update_user(user_id: str, user: UserIn):
    return await modify_user(user_id, user)

@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    return await remove_user(user_id)