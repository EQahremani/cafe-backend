from fastapi import APIRouter

router = APIRouter()

tables = [
    {"id": 1, "number": 1, "token": "t1abc"},
    {"id": 2, "number": 2, "token": "t2abc"},
    {"id": 3, "number": 3, "token": "t3abc"},
]

@router.get("/")
def get_tables():
    return tables