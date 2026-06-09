from app.db.database import SessionLocal
from app.models.menu import Menu

db = SessionLocal()

items = [
    Menu(name="اسپرسو", price=85000, category="coffee"),
    Menu(name="کاپوچینو", price=120000, category="coffee"),
    Menu(name="لاته", price=135000, category="coffee"),
]

db.add_all(items)
db.commit()

print("Menu seeded successfully ☕")