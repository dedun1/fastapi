from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi1.databases.db import get_db, Base, engine
from fastapi1.models.users import UserInsertion, UserRequest, UserResponse
from fastapi1.controllers.user_repository import (
    get_all_users, get_user, create_user, update_user, remove_user
)

Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[UserResponse])
async def list_users(db: Session = Depends(get_db)):
    return await get_all_users(db)

@router.get("/{user_id}", response_model=UserResponse)
async def retrieve_user(user_id: int, db: Session = Depends(get_db)):
    return await get_user(user_id, db)

@router.post("/", response_model=UserResponse, status_code=201)
async def add_user(user: UserInsertion, db: Session = Depends(get_db)):
    return await create_user(user, db)

@router.put("/{user_id}", response_model=UserResponse)
async def edit_user(user_id: int, user: UserRequest, db: Session = Depends(get_db)):
    return await update_user(user_id, user, db)

@router.delete("/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    return await remove_user(user_id, db)

