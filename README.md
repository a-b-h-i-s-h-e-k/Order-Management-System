# 🚀 Order Management System — Capstone Backend Project

## 📌 Overview

This project is a **production-style Order Management System** built with **FastAPI**, **SQLAlchemy**, and **JWT-based authentication**.

It is designed as a capstone backend project that combines multiple important backend engineering concepts into one coherent system.

The application supports:

* user registration and login
* JWT authentication
* role-based authorization
* product management
* order creation
* stock validation
* order status management
* background notification simulation
* caching
* automated testing

This project goes beyond a basic CRUD API and demonstrates how multiple backend concepts work together in a realistic business workflow.

---

## 🎯 Project Goals

The goal of this project is to simulate a real backend service for an e-commerce or internal order-processing platform.

It is built to demonstrate strong understanding of:

* backend architecture
* authentication and authorization
* relational database design
* transactions and data integrity
* role-based access control
* service-layer business logic
* API design
* testing

This makes it a strong portfolio project for Python backend developer roles.

---

## 🏗️ Tech Stack

* **FastAPI** — web framework
* **SQLAlchemy** — ORM for database interaction
* **SQLite** — database for local development
* **JWT / python-jose** — token-based authentication
* **Passlib with bcrypt** — password hashing
* **Pytest** — automated testing
* **Pydantic** — request and response validation

---

## 📂 Project Structure

```text
order-management-system/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── config.py
│   ├── security.py
│   ├── dependencies.py
│   ├── services.py
│   ├── cache.py
│   ├── logger.py
│   ├── worker.py
│   └── routers/
│       ├── auth.py
│       ├── users.py
│       ├── products.py
│       └── orders.py
│
├── tests/
│   └── test_app.py
│
├── requirements.txt
└── README.md
```

---

## 🧠 System Design Overview

This application is structured using a layered backend architecture.

### Main layers

* **Routers** handle incoming HTTP requests
* **Schemas** validate request and response data
* **Services** contain business logic
* **Models** define database tables and relationships
* **Dependencies** manage shared logic such as authentication and database sessions
* **Security** handles password hashing and JWT token logic

This separation makes the code easier to maintain, test, and extend.

---

## 👥 User Roles

The system supports role-based access control.

### Roles

* **customer**

  * register and log in
  * browse products
  * place orders
  * view personal orders

* **admin**

  * all customer permissions
  * create products
  * view all users
  * view all orders
  * update order statuses

This allows the system to demonstrate both authentication and authorization.

---

## 🔐 Authentication and Authorization

Authentication is implemented using **JWT access tokens**.

### Authentication flow

1. a user registers with email and password
2. the password is hashed using bcrypt before storage
3. the user logs in with email and password
4. the API returns a JWT access token
5. the client sends the token in the `Authorization` header
6. protected routes verify the token and identify the current user

### Authorization flow

Protected endpoints use role checks to control access.

For example:

* only admins can create products
* only admins can update order status
* customers can only view their own orders through `/orders/me`

---

## 🗄️ Database Design

The database uses relational modeling.

### Main entities

#### User

Represents an authenticated user of the system.

Important fields:

* `id`
* `email`
* `hashed_password`
* `role`

#### Product

Represents a product that can be ordered.

Important fields:

* `id`
* `name`
* `price`
* `stock`

#### Order

Represents a customer order.

Important fields:

* `id`
* `user_id`
* `status`
* `total_amount`
* `created_at`

#### OrderItem

Represents the individual items inside an order.

Important fields:

* `id`
* `order_id`
* `product_id`
* `quantity`
* `unit_price`

### Relationships

* one user can have many orders
* one order can have many order items
* one product can appear in many order items

This structure reflects a realistic order-processing schema.

---

## 📦 Order Lifecycle

The application models a simplified but realistic order lifecycle.

### Supported statuses

* `pending`
* `paid`
* `shipped`
* `completed`
* `cancelled`

Admins can update order status through a protected endpoint.

This simulates how order flow is usually managed in real systems.

---

## ✅ Business Rules Implemented

This project includes important business rules.

### 1. Product stock validation

Before creating an order, the system checks whether enough stock exists.

If stock is insufficient, the request fails with a clear error.

### 2. Stock deduction

When an order is created successfully, stock is reduced immediately.

### 3. Total amount calculation

The total order amount is calculated using:

* product price
* quantity
* all order items

### 4. Minimum order structure

An order must include at least one item.

### 5. Role protection

Certain actions are restricted to admin users only.

These rules move the project beyond simple CRUD and into real business logic.

---

## ⚙️ Caching

The application includes a small in-memory **TTL cache** for the product list endpoint.

### Why caching is useful

Caching helps reduce unnecessary repeated database queries and improves response speed.

### What is cached

The `/products/` endpoint caches the product list for a short time window.

### Why this matters

Although simple, this demonstrates awareness of backend performance optimization and system behavior.

In production, this type of cache would typically be replaced by Redis or another distributed cache.

---

## 🔁 Background Tasks

The project includes a simulated background task for order notifications.

After an order is created, the system schedules a background notification function.

This demonstrates separation between:

* request-response flow
* asynchronous side effects

In production, this would usually be handled by tools such as:

* Celery
* Redis Queue
* RabbitMQ
* Kafka-based workers

For portfolio and learning purposes, this project uses a lightweight simulation.

---

## 📡 API Endpoints

## Authentication

### Register user

```http
POST /auth/register
```

### Login user

```http
POST /auth/login
```

---

## Users

### Get current user

```http
GET /users/me
```

### Get all users (admin only)

```http
GET /users/
```

---

## Products

### Create product (admin only)

```http
POST /products/
```

### Get all products

```http
GET /products/
```

---

## Orders

### Create order

```http
POST /orders/
```

### Get my orders

```http
GET /orders/me
```

### Get all orders (admin only)

```http
GET /orders/
```

### Update order status (admin only)

```http
PATCH /orders/{order_id}/status
```

---

## 🧪 Example Workflow

A typical workflow looks like this:

1. admin logs in
2. admin creates products
3. customer registers
4. customer logs in
5. customer places an order
6. stock is validated and reduced
7. order total is calculated
8. order notification is triggered
9. admin views all orders
10. admin updates order status

This reflects a realistic end-to-end backend use case.

---

## ▶️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/order-management-system.git
cd order-management-system
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

### 5. Open API docs

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

The project includes automated tests for:

* user registration and login
* admin product creation
* successful order placement
* insufficient stock handling

Run tests with:

```bash
pytest
```

Testing is an important part of production backend development because it verifies that both technical behavior and business rules work correctly.

---

## 🧠 Key Concepts Demonstrated

This project demonstrates many important backend engineering skills:

* REST API design
* JWT authentication
* role-based authorization
* relational data modeling
* service-layer architecture
* dependency injection
* business rule enforcement
* basic caching
* background task simulation
* testing with pytest

Because it combines these areas into one coherent system, it serves as a strong capstone backend portfolio project.

---

## 💡 Why This Project Is Strong for a Portfolio

Many portfolio projects stop at simple CRUD endpoints.

This project is stronger because it includes:

* user identity and permissions
* realistic business workflows
* inventory validation
* order lifecycle logic
* separated architecture
* testing
* performance-minded design through caching

This helps demonstrate readiness for real backend work rather than just tutorial-level coding.

---

## ⚡ Possible Future Improvements

This system can be extended further in several production-grade directions:

* PostgreSQL instead of SQLite
* Alembic database migrations
* Redis caching
* Celery or RQ for background jobs
* payment gateway simulation
* order cancellation stock restoration
* Docker support
* CI/CD pipeline
* API versioning
* audit logs
* webhooks for order events
* admin dashboard integration

These improvements can turn the project into an even more advanced backend system.

---

## 👨‍💻 Conclusion

This Order Management System is designed as a capstone backend project that combines the most important concepts needed by a Python backend developer.

It demonstrates not just how to build endpoints, but how to design a coherent backend system with:

* security
* data integrity
* role-based access
* business logic
* scalability thinking
* testability


