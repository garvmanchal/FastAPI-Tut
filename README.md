# FastAPI-Tut

A **FastAPI backend project** built to practice REST API development, database integration, authentication basics, Pydantic validation, and CRUD operations using Python.

## 🚀 Features

* User registration
* User login
* Product management
* Create, read, update and delete products
* Product stock management
* Order creation
* Stock availability checking
* Automatic order total calculation
* SQLAlchemy database integration
* Environment-based database configuration
* Interactive FastAPI API documentation

## 🛠️ Tech Stack

* **Python**
* **FastAPI** — API framework
* **Uvicorn** — ASGI server
* **SQLAlchemy** — ORM and database interaction
* **Pydantic** — Request/data validation
* **Pydantic Settings** — Environment configuration
* **Git & GitHub**

## 📁 Project Structure

```text
FastAPI-Tut/
│
├── core/
│   └── config.py              # Application configuration
│
├── db/
│   ├── database.py            # Database connection and session
│   ├── db_model.py            # SQLAlchemy database models
│   └── products.py            # Product API routes
│
├── models/
│   └── schemas.py             # Pydantic request schemas
│
├── routers/
│   ├── user.py                # User registration/login
│   └── order.py               # Order API routes
│
├── main.py                    # FastAPI application entry point
├── requirements.txt            # Project dependencies
├── .gitignore                 # Ignored files
└── README.md                  # Project documentation
```

## 🗄️ Database

The project uses **SQLAlchemy** for database operations.

The database engine is created using the configured database URL, and a SQLAlchemy session is provided to the API routes through a `get_db()` dependency.

The project currently defines three main database models:

### Product

* `id`
* `name`
* `quantity`
* `price`
* `shop_id`

### User

* `id`
* `name`
* `email`
* `password`

### Order

* `id`
* `name`
* `quantity`
* `total_price`

These models are defined using SQLAlchemy.

## 👤 User APIs

### Register

```http
POST /register
```

Creates a new user using name, email and password.

### Login

```http
POST /login
```

Checks the provided email and password against the user stored in the database.

The request schemas use Pydantic, including `EmailStr` validation for email fields.

## 📦 Product APIs

### Get All Products

```http
GET /products
```

Returns all products from the database.

### Add Product

```http
POST /products
```

Adds a new product with:

* Name
* Quantity
* Price
* Shop ID

### Update Product

```http
PUT /products/{id}
```

Updates an existing product.

### Delete Product

```http
DELETE /products/{id}
```

Deletes an existing product.

The product router implements these CRUD operations using SQLAlchemy database queries.

## 🛒 Order API

### Create Order

```http
POST /order
```

The order API:

1. Finds the requested product.
2. Checks whether enough stock is available.
3. Calculates the total price.
4. Creates the order.
5. Reduces the product quantity.
6. Saves the changes to the database.

The total price is calculated using the product price multiplied by the requested quantity.

## ⚙️ Configuration

Database configuration is loaded from a `.env` file using Pydantic Settings. The application expects a `DATABASE_URL`/database URL configuration value rather than hard-coding the database connection details.

Create a `.env` file in the project root:

```env
DATABASE_URL=your_database_url
```

**Do not commit `.env` to GitHub.**

The `.gitignore` file should contain:

```gitignore
.env
venv/
__pycache__/
```

## 🔧 Installation

Clone the repository:

```bash
git clone https://github.com/garvmanchal/FastAPI-Tut.git
cd FastAPI-Tut
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## 📚 API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

## 🎯 Learning Goals

This project was created to practice:

* FastAPI fundamentals
* REST API development
* API routing
* Request validation with Pydantic
* SQLAlchemy ORM
* Database sessions
* CRUD operations
* Dependency injection
* Environment variables
* Basic user authentication
* Product and order management

## 📌 Project Status

🚧 **Learning Project — Work in Progress**

The project is being developed while learning and practicing FastAPI and backend development concepts.

## 👨‍💻 Author

**Garv Manchal**

GitHub: https://github.com/garvmanchal
