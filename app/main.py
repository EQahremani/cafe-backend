from fastapi import FastAPI
from app.routers import menu, orders, admin


app = FastAPI(title="Cafe Noghte API ☕")

# اتصال ماژول‌ها
app.include_router(menu.router, prefix="/api/v1/menu", tags=["Menu"])
app.include_router(orders.router, prefix="/api/v1/orders", tags=["Orders"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["admin"])

@app.get("/")
def root():
    return {"message": "Cafe Noghte API is running 🚀"}
from app.routers import menu, orders, tables, auth, admin
app.include_router(tables.router, prefix="/api/v1/tables", tags=["Tables"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(orders.router, prefix="/api/v1/orders", tags=["orders"])
from app.routers import admin
app.include_router(
    admin.router,
    prefix="/api/v1/admin",
    tags=["admin"]
)
import os

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))