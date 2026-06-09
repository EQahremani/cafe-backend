from app.db.database import SessionLocal
from app.models.user import User

db = SessionLocal()

admin = User(
    username="admin",
    password="123456",
    role="admin"
)

db.add(admin)
db.commit()

print("Admin created successfully")

