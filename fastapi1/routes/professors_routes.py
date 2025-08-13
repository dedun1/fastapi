from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi1.databases.db import get_db, Base, engine
from fastapi1.models.professors import ProfessorIn, ProfessorOut
from fastapi1.controllers.professor_repository import (
    get_all_professors, get_professor, create_professor,
    update_professor, remove_professor, get_minister   # <-- add get_minister
)

Base.metadata.create_all(bind=engine)
router = APIRouter(prefix="/professors", tags=["professors"])

@router.get("/", response_model=list[ProfessorOut])
async def list_professors(db: Session = Depends(get_db)):
    return await get_all_professors(db)

# GOOD: put this first
@router.get("/minister", response_model=ProfessorOut)
async def minister(db: Session = Depends(get_db)):
    return await get_minister(db)

# Then the by-id route
@router.get("/{professor_id}", response_model=ProfessorOut)
async def retrieve_professor(professor_id: int, db: Session = Depends(get_db)):
    return await get_professor(professor_id, db)


@router.post("/", response_model=ProfessorOut, status_code=201)
async def add_professor(body: ProfessorIn, db: Session = Depends(get_db)):
    return await create_professor(body, db)

@router.put("/{professor_id}", response_model=ProfessorOut)
async def edit_professor(professor_id: int, body: ProfessorIn, db: Session = Depends(get_db)):
    return await update_professor(professor_id, body, db)

@router.delete("/{professor_id}")
async def delete_professor(professor_id: int, db: Session = Depends(get_db)):
    return await remove_professor(professor_id, db)
