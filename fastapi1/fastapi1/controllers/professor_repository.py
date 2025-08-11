from typing import List
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi1.models.professors import ProfessorInsertion, ProfessorRequest, ProfessorResponse
from fastapi1.models.orm_models import ProfessorORM

async def get_all_professors(db: Session) -> List[ProfessorResponse]:
    result = db.execute(select(ProfessorORM).order_by(ProfessorORM.id.asc()))
    return [ProfessorResponse.model_validate(p) for p in result.scalars().all()]

async def get_professor(professor_id: int, db: Session) -> ProfessorResponse:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")
    return ProfessorResponse.model_validate(obj)

async def create_professor(to_insert: ProfessorInsertion, db: Session) -> ProfessorResponse:
    obj = ProfessorORM(name=to_insert.name, age=to_insert.age, email=to_insert.email)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return ProfessorResponse.model_validate(obj)

async def update_professor(professor_id: int, to_update: ProfessorRequest, db: Session) -> ProfessorResponse:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")

    if to_update.name is not None:
        obj.name = to_update.name
    if to_update.age is not None:
        obj.age = to_update.age
    if to_update.email is not None:
        obj.email = to_update.email

    db.commit()
    db.refresh(obj)
    return ProfessorResponse.model_validate(obj)

async def remove_professor(professor_id: int, db: Session) -> dict:
    obj = db.get(ProfessorORM, professor_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Professor not found")
    db.delete(obj)
    db.commit()
    return {"deleted": True, "id": professor_id}

