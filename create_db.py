from app.db.database import Base, engine

from app.models.menu import Menu
from app.models.user import User
from app.models.order import Order

Base.metadata.create_all(bind=engine)

print("Database tables created successfully")
