from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine, SessionLocal
from app import models
from app.security import hash_password

client = TestClient(app)


def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def create_admin_user():
    db = SessionLocal()
    admin = models.User(
        email="admin@test.com",
        hashed_password=hash_password("admin123"),
        role="admin",
    )
    db.add(admin)
    db.commit()
    db.close()


def login(email: str, password: str):
    response = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    return response.json()["access_token"]


def test_register_and_login():
    reset_database()

    register_response = client.post(
        "/auth/register",
        json={"email": "user@test.com", "password": "123456"},
    )
    assert register_response.status_code == 200

    login_response = client.post(
        "/auth/login",
        json={"email": "user@test.com", "password": "123456"},
    )
    assert login_response.status_code == 200
    assert "access_token" in login_response.json()


def test_admin_can_create_product():
    reset_database()
    create_admin_user()
    token = login("admin@test.com", "admin123")

    response = client.post(
        "/products/",
        json={"name": "Laptop", "price": 1000, "stock": 10},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"


def test_customer_can_place_order():
    reset_database()
    create_admin_user()

    admin_token = login("admin@test.com", "admin123")

    client.post(
        "/auth/register",
        json={"email": "customer@test.com", "password": "123456"},
    )
    customer_token = login("customer@test.com", "123456")

    create_product_response = client.post(
        "/products/",
        json={"name": "Mouse", "price": 50, "stock": 20},
        headers={"Authorization": f"Bearer {admin_token}"},
    )

    product_id = create_product_response.json()["id"]

    order_response = client.post(
        "/orders/",
        json={"items": [{"product_id": product_id, "quantity": 2}]},
        headers={"Authorization": f"Bearer {customer_token}"},
    )

    assert order_response.status_code == 200
    assert order_response.json()["total_amount"] == 100.0
    assert len(order_response.json()["items"]) == 1


def test_order_fails_when_stock_insufficient():
    reset_database()
    create_admin_user()

    admin_token = login("admin@test.com", "admin123")

    client.post(
        "/auth/register",
        json={"email": "customer2@test.com", "password": "123456"},
    )
    customer_token = login("customer2@test.com", "123456")

    create_product_response = client.post(
        "/products/",
        json={"name": "Keyboard", "price": 70, "stock": 1},
        headers={"Authorization": f"Bearer {admin_token}"},
    )

    product_id = create_product_response.json()["id"]

    order_response = client.post(
        "/orders/",
        json={"items": [{"product_id": product_id, "quantity": 5}]},
        headers={"Authorization": f"Bearer {customer_token}"},
    )

    assert order_response.status_code == 400
    assert "Insufficient stock" in order_response.json()["detail"]