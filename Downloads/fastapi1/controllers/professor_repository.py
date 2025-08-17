from bson import ObjectId
from fastapi import HTTPException
from databases.db import professor_collection
from models.professors import ProfessorIn, ProfessorOut, ProfessorDB

async def create_professor(prof: ProfessorIn) -> ProfessorOut:
    to_insert = ProfessorDB(
        id=str(ObjectId()),
        name=prof.name,
        age=prof.age,
        email=prof.email
    )
    result = await professor_collection.insert_one(to_insert.model_dump())
    return ProfessorOut(
        id=str(result.inserted_id),
        name=to_insert.name,
        age=to_insert.age,
        email=to_insert.email
    )
