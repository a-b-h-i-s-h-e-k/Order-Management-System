from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, users, products, orders

app = FastAPI(title="Order Management System")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)


@app.get("/")
def root():
    return {"message": "Order Management System running"}