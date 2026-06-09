from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    table_token = Column(String)
    items = Column(String) 
    status = Column(String, default="pending")