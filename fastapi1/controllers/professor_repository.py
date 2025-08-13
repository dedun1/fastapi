from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from fastapi1.models.professors import ProfessorIn, ProfessorDB, ProfessorOut
from fastapi1.models.orm_models import ProfessorORM

async def create_professor(prof: ProfessorIn, db: Session) -> ProfessorOut:
    to_db = ProfessorDB(name=prof.name, age=prof.age, email=prof.email)
    obj = ProfessorORM(name=to_db.name, age=to_db.age, email=to_db.email)
    try:
        db.add(obj)
        db.commit()
        db.refresh(obj)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
    return ProfessorOut.model_validate(obj)

async def get_all_professors(db: Session) -> List[ProfessorOut]:
    result = db.execute(select(ProfessorORM).order_by(ProfessorORM.id.asc()))
    return [ProfessorOut.model_validate(p) for p in result.scalars().all()]

async def get_minister(db: Session) -> ProfessorOut:
    # “Minister” = oldest professor currently in DB
    result = db.execute(
        select(ProfessorORM).order_by(ProfessorORM.age.desc()).limit(1)
    )
    obj = result.scalar_one_or_none()
    if not obj:
        raise HTTPException(status_code=404, detail="No professors found")
    return ProfessorOut.model_validate(obj)


async def get_professor(professor_id: int, db: Session) -> ProfessorOut:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")
    return ProfessorOut.model_validate(obj)

async def update_professor(professor_id: int, prof: ProfessorIn, db: Session) -> ProfessorOut:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")

    to_db = ProfessorDB(name=prof.name, age=prof.age, email=prof.email)
    obj.name = to_db.name
    obj.age = to_db.age
    obj.email = to_db.email

    try:
        db.commit()
        db.refresh(obj)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
    return ProfessorOut.model_validate(obj)

async def remove_professor(professor_id: int, db: Session) -> dict:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")
    db.delete(obj)
    db.commit()
    return {"deleted": True, "id": professor_id}

