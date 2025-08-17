from fastapi import APIRouter
from models.professors import ProfessorIn, ProfessorOut
from controllers.professor_repository import create_professor

router = APIRouter()

@router.post("/professors", response_model=ProfessorOut)
async def add_professor(professor: ProfessorIn):
    return await create_professor(professor)
