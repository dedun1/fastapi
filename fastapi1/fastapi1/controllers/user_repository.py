from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from fastapi1.models.users import UserIn, UserDB, UserOut
from fastapi1.models.orm_models import UserORM

# CREATE (UserIn -> UserDB -> ORM -> commit -> UserOut)
async def create_user(user: UserIn, db: Session) -> UserOut:
    to_db = UserDB(name=user.name, age=user.age, email=user.email)

    obj = UserORM(name=to_db.name, age=to_db.age, email=to_db.email)
    try:
        db.add(obj)
        db.commit()
        db.refresh(obj)  # pulls id + created_at from DB
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    return UserOut.model_validate(obj)

# READ (list)
async def get_all_users(db: Session) -> List[UserOut]:
    result = db.execute(select(UserORM).order_by(UserORM.id.asc()))
    return [UserOut.model_validate(u) for u in result.scalars().all()]

# READ (one)
async def get_user(user_id: int, db: Session) -> UserOut:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")
    return UserOut.model_validate(obj)

# UPDATE (full update like your Mongo modify_user: takes UserIn, builds UserDB)
async def update_user(user_id: int, user: UserIn, db: Session) -> UserOut:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")

    to_db = UserDB(name=user.name, age=user.age, email=user.email)
    obj.name = to_db.name
    obj.age = to_db.age
    obj.email = to_db.email

    try:
        db.commit()
        db.refresh(obj)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    return UserOut.model_validate(obj)

# DELETE
async def remove_user(user_id: int, db: Session) -> dict:
    obj = db.get(UserORM, user_id)
    if not obj:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(obj)
    db.commit()
    return {"deleted": True, "id": user_id}
