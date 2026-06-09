from app.db.database import SessionLocal
from app.models.menu import Menu

db = SessionLocal()

items = db.query(Menu).all()

for item in items:
    print(f"{item.id} | {item.name} | {item.price}")
