from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.user import User

router = APIRouter()

@router.post("/login")
def login(data: dict):

    db = SessionLocal()

    user = db.query(User).filter(
        User.username == data["username"]
    ).first()

    if not user:
        return {"success": False, "message": "user not found"}

    if user.password != data["password"]:
        return {"success": False, "message": "wrong password"}

    return {
        "success": True,
        "username": user.username,
        "role": user.role
    }

