import asyncio
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status

from . import models
from .security import hash_password
from .worker import send_order_notification


def create_user(db: Session, email: str, password: str, role: str = "customer"):
    user = models.User(
        email=email,
        hashed_password=hash_password(password),
        role=role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_all_users(db: Session):
    return db.query(models.User).all()


def create_product(db: Session, name: str, price: float, stock: int):
    product = models.Product(name=name, price=price, stock=stock)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_all_products(db: Session):
    return db.query(models.Product).all()


def get_product_by_id(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def create_order(db: Session, user_id: int, items_data: list[dict], user_email: str):
    if not items_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Order must contain at least one item",
        )

    order = models.Order(user_id=user_id, status="pending", total_amount=0.0)
    db.add(order)
    db.flush()

    total_amount = 0.0

    for item in items_data:
        product = get_product_by_id(db, item["product_id"])
        if not product:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product {item['product_id']} not found",
            )

        if product.stock < item["quantity"]:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for product {product.id}",
            )

        product.stock -= item["quantity"]

        order_item = models.OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item["quantity"],
            unit_price=product.price,
        )
        db.add(order_item)
        total_amount += product.price * item["quantity"]

    order.total_amount = total_amount
    db.commit()
    db.refresh(order)

    asyncio.create_task(send_order_notification(user_email, order.id))

    return (
        db.query(models.Order)
        .options(joinedload(models.Order.items))
        .filter(models.Order.id == order.id)
        .first()
    )


def get_my_orders(db: Session, user_id: int):
    return (
        db.query(models.Order)
        .options(joinedload(models.Order.items))
        .filter(models.Order.user_id == user_id)
        .all()
    )


def get_all_orders(db: Session):
    return (
        db.query(models.Order)
        .options(joinedload(models.Order.items))
        .all()
    )


def update_order_status(db: Session, order_id: int, new_status: str):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    allowed_statuses = {"pending", "paid", "shipped", "completed", "cancelled"}
    if new_status not in allowed_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid status",
        )

    order.status = new_status
    db.commit()
    db.refresh(order)
    return order