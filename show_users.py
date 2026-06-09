from app.db.database import SessionLocal
from app.models.user import User

db = SessionLocal()

users = db.query(User).all()

for user in users:
    print(user.id, user.username, user.role)
