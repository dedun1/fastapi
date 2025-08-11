from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi1.databases.db import get_db, Base, engine
from fastapi1.models.users import UserIn, UserOut
from fastapi1.controllers.user_repository import (
    create_user, get_all_users, get_user, update_user, remove_user
)

Base.metadata.create_all(bind=engine)
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[UserOut])
async def list_users(db: Session = Depends(get_db)):
    return await get_all_users(db)

@router.get("/{user_id}", response_model=UserOut)
async def retrieve_user(user_id: int, db: Session = Depends(get_db)):
    return await get_user(user_id, db)

@router.post("/", response_model=UserOut, status_code=201)
async def add_user(body: UserIn, db: Session = Depends(get_db)):
    return await create_user(body, db)

@router.put("/{user_id}", response_model=UserOut)
async def edit_user(user_id: int, body: UserIn, db: Session = Depends(get_db)):
    return await update_user(user_id, body, db)

@router.delete("/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    return await remove_user(user_id, db)
