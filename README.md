# 🛒 CodeAlpha E-Commerce Store

A full-stack e-commerce web application built using Django and Python as part of my CodeAlpha internship.

## 🚀 Features

- User registration and login
- User logout
- Product listing
- Product details
- Product search
- Category filtering
- Add products to cart
- Increase and decrease cart quantity
- Remove products from cart
- Checkout system
- Order placement
- My Orders page
- Order status display
- Automatic stock reduction after ordering
- Django Admin panel
- Responsive design

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git
- GitHub

## 📂 Project Structure

```text
Interenship/
│
├── ecommerce/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── store/
│   ├── migrations/
│   ├── templates/
│   │   └── store/
│   │       ├── home.html
│   │       ├── cart.html
│   │       ├── checkout.html
│   │       ├── login.html
│   │       ├── my_orders.html
│   │       ├── product_detail.html
│   │       └── register.html
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ How to Run

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Start the Django server

```bash
python manage.py runserver
```

### 6. Open the application

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## 🔐 Admin Panel

The project includes a Django Admin panel for managing products and orders.

Open:

```text
http://127.0.0.1:8000/admin/
```

To create an admin account:

```bash
python manage.py createsuperuser
```

Follow the instructions shown in the terminal.

## 🛍️ Main Pages

| Page | Description |
|---|---|
| Home | Browse available products |
| Product Details | View detailed product information |
| Cart | Add, remove and manage products |
| Checkout | Review and place orders |
| My Orders | View previously placed orders |
| Login | Login to an existing account |
| Register | Create a new account |
| Admin | Manage products and orders |

## 📦 Order Workflow

```text
Browse Products
      ↓
View Product
      ↓
Add to Cart
      ↓
Manage Cart
      ↓
Checkout
      ↓
Place Order
      ↓
Stock Updated
      ↓
My Orders
```

## 🔎 Search and Filtering

The store provides:

- Product search
- Category filtering
- Product details
- Stock information
- Product pricing

Users can quickly find products using the search and category filter options.

## 🛒 Shopping Cart

The shopping cart allows users to:

- Add products
- Increase quantity
- Decrease quantity
- Remove products
- View individual item totals
- View the complete cart total

## 📋 Order Management

After placing an order, the order is stored in the Django database.

Users can view:

- Product name
- Quantity
- Product price
- Order total
- Order date
- Order status

Orders can be managed through the Django Admin panel.

## 📦 Stock Management

When an order is successfully placed, the product stock is automatically reduced according to the ordered quantity.

## 🎯 Project Objective

The objective of this project is to build a functional e-commerce web application using Django and Python.

The project demonstrates important web development concepts including:

- Django models
- Django views
- Django templates
- URL routing
- User authentication
- Database operations
- CRUD operations
- JavaScript
- Local storage
- Shopping cart functionality
- Order management
- Django Admin

## 📚 What I Learned

Through this project, I gained practical experience in:

- Python and Django development
- Building full-stack web applications
- Creating and managing databases
- Implementing user authentication
- Working with Django templates
- Handling forms and POST requests
- Managing shopping cart functionality
- Creating an order management system
- Using Git and GitHub
- Debugging and testing a Django application

## 👨‍💻 Author

**Akhil Parella**

## 📌 Internship

**CodeAlpha Internship — E-Commerce Store**

## 📜 License

This project was developed for educational and internship purposes.