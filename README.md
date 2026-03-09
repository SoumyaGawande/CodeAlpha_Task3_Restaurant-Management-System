# CodeAlpha Task 3 – Restaurant Management System

## Overview

This project is a backend system for a **Restaurant Management System** built using **Django** and **Django REST Framework**.

The system allows restaurant staff to manage menu items, tables, orders, reservations, and inventory through REST APIs and an admin dashboard.

---

## Features

### Menu Management

* Add and update menu items
* View available menu items

### Order Management

* Place orders for tables
* Orders can contain multiple menu items
* Inventory updates automatically when orders are placed

### Table Management

* Manage restaurant tables
* Track table availability

### Reservations

* Reserve tables for customers
* Prevent double booking of tables
* Check table availability

### Inventory Management

* Track inventory items
* Automatically reduce inventory when orders are placed

### Admin Panel

The Django admin panel allows administrators to manage:

* Menu Items
* Tables
* Orders
* Reservations
* Inventory

---

## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite
* Git & GitHub

---

## Project Structure

```
restaurant-management-system
│
└── restaurant
    ├── manage.py
    ├── db.sqlite3
    │
    ├── api
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   ├── urls.py
    │   ├── admin.py
    │   └── migrations
    │
    └── restaurant
        ├── settings.py
        ├── urls.py
        ├── asgi.py
        └── wsgi.py
```

---

## Installation

Clone the repository:

```
git clone https://github.com/SoumyaGawande/CodeAlpha_Task-3_Restaurant-Management-System.git
```

Navigate to the project:

```
cd restaurant
```

Install dependencies:

```
pip install -r requirements.txt
```

Run database migrations:

```
python manage.py migrate
```

Start the server:

```
python manage.py runserver
```

---

## API Endpoints

| Endpoint             | Description           |
| -------------------- | --------------------- |
| `/api/menu/`         | Manage menu items     |
| `/api/tables/`       | Manage tables         |
| `/api/inventory/`    | Manage inventory      |
| `/api/orders/`       | Place and view orders |
| `/api/reservations/` | Reserve tables        |

---

## Admin Panel

Access the admin dashboard:

```
http://127.0.0.1:8000/admin/
```

Login using the superuser credentials created with:

```
python manage.py createsuperuser
```

---
