from fastapi import APIRouter

router = APIRouter()

carts = {}
orders = []

@router.post("/cart/add")
def add_to_cart(table_token: str, item: dict):
    if table_token not in carts:
        carts[table_token] = []

    carts[table_token].append(item)

    return {
        "message": "added to cart",
        "cart": carts[table_token]
    }


@router.get("/cart/{table_token}")
def get_cart(table_token: str):
    return carts.get(table_token, [])


# 🟢 مرحله مهم: Checkout
@router.post("/checkout")
def checkout(table_token: str):
    cart = carts.get(table_token, [])

    if not cart:
        return {"message": "cart is empty"}

    total = sum(item["price"] * item["quantity"] for item in cart)

    order = {
        "id": len(orders) + 1,
        "table": table_token,
        "items": cart,
        "total": total,
        "status": "new"
    }

    orders.append(order)

    # خالی کردن سبد بعد از ثبت سفارش
    carts[table_token] = []

    return order


# 🟢 دیدن همه سفارش‌ها (برای کافه)
@router.get("/all")
def get_orders():
    return orders
from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.order import Order

router = APIRouter()

@router.post("/create")
def create_order(data: dict):

    db = SessionLocal()

    order = Order(
        table_token=data["table_token"],
        items=str(data["items"]),
        status="pending"
    )

    db.add(order)
    db.commit()

    return {
        "success": True,
        "order_id": order.id
    }
