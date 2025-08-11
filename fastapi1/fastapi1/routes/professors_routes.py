from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi1.databases.db import get_db, Base, engine
from fastapi1.models.professors import ProfessorInsertion, ProfessorRequest, ProfessorResponse
from fastapi1.controllers.professor_repository import (
    get_all_professors, get_professor, create_professor, update_professor, remove_professor
)

Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/professors", tags=["professors"])

@router.get("/", response_model=list[ProfessorResponse])
async def list_professors(db: Session = Depends(get_db)):
    return await get_all_professors(db)

@router.get("/{professor_id}", response_model=ProfessorResponse)
async def retrieve_professor(professor_id: int, db: Session = Depends(get_db)):
    return await get_professor(professor_id, db)

@router.post("/", response_model=ProfessorResponse, status_code=201)
async def add_professor(professor: ProfessorInsertion, db: Session = Depends(get_db)):
    return await create_professor(professor, db)

@router.put("/{professor_id}", response_model=ProfessorResponse)
async def edit_professor(professor_id: int, professor: ProfessorRequest, db: Session = Depends(get_db)):
    return await update_professor(professor_id, professor, db)

@router.delete("/{professor_id}")
async def delete_professor(professor_id: int, db: Session = Depends(get_db)):
    return await remove_professor(professor_id, db)

