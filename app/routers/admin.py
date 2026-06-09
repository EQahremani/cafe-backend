from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.menu import Menu

router = APIRouter()

@router.put("/menu/{item_id}")
def update_price(item_id: int, data: dict):

    db = SessionLocal()

    item = db.query(Menu).filter(Menu.id == item_id).first()

    if not item:
        return {"success": False, "message": "item not found"}

    if "price" in data:
        item.price = data["price"]

    db.commit()

    return {
        "success": True,
        "message": "price updated",
        "item": {
            "id": item.id,
            "name": item.name,
            "price": item.price
        }
    }
from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.order import Order

router = APIRouter()

@router.get("/orders")
def get_orders():

    db = SessionLocal()

    orders = db.query(Order).all()

    result = []

    for o in orders:
        result.append({
            "id": o.id,
            "table_token": o.table_token,
            "items": o.items,
            "status": o.status
        })

    return {
        "success": True,
        "orders": result
    }
@router.put("/order/{order_id}")
def update_order(order_id: int, data: dict):

    db = SessionLocal()

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        return {"success": False, "message": "order not found"}

    if "status" in data:
        order.status = data["status"]

    db.commit()

    return {
        "success": True,
        "message": "order updated",
        "order": {
            "id": order.id,
            "status": order.status
        }
    }
