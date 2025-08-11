from typing import List
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi1.models.users import UserInsertion, UserRequest, UserResponse
from fastapi1.models.orm_models import UserORM

async def get_all_users(db: Session) -> List[UserResponse]:
    result = db.execute(select(UserORM).order_by(UserORM.id.asc()))
    return [UserResponse.model_validate(u) for u in result.scalars().all()]

async def get_user(user_id: int, db: Session) -> UserResponse:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")
    return UserResponse.model_validate(obj)

async def create_user(to_insert: UserInsertion, db: Session) -> UserResponse:
    obj = UserORM(name=to_insert.name, age=to_insert.age, email=to_insert.email)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return UserResponse.model_validate(obj)

async def update_user(user_id: int, to_update: UserRequest, db: Session) -> UserResponse:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")

    # Partial update: only change fields that were provided
    if to_update.name is not None:
        obj.name = to_update.name
    if to_update.age is not None:
        obj.age = to_update.age
    if to_update.email is not None:
        obj.email = to_update.email

    db.commit()
    db.refresh(obj)
    return UserResponse.model_validate(obj)

async def remove_user(user_id: int, db: Session) -> dict:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(obj)
    db.commit()
    return {"deleted": True, "id": user_id}