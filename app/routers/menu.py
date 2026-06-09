from fastapi import APIRouter, Query

router = APIRouter()

menu = [
    {"id": 1, "name": "اسپرسو", "price": 85000, "category": "coffee"},
    {"id": 2, "name": "کاپوچینو", "price": 120000, "category": "coffee"},
    {"id": 3, "name": "لاته", "price": 135000, "category": "coffee"},
]

@router.get("/")
def get_menu(table: str = Query(None)):
    return {
        "table_token": table,
        "menu": menu
    }