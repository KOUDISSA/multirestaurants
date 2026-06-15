# Multirestaurants API

Built with Django REST Framework

A Multi-Restaurant Management REST API that allows managing 
multiple restaurants from a single centralized system.
Each restaurant has its own menu, cart, orders and staff.

---

## Technologies

- Python 3
- Django
- Django REST Framework
- Djoser
- SQLite 3

---

## Installation

```bash
git clone https://github.com/[username]/[repo]
cd [repo]
pipenv install
pipenv run python manage.py migrate
pipenv run python manage.py runserver
```

---

##  Available Endpoints

### Neighborhood & Restaurants

**`/api/neighborhood`**

View and manage neighborhoods where restaurants are located.

**`/api/restaurants`**

View all available restaurants.

**`/api/restaurants/<int:pk>`**

Retrieve, update or delete a specific restaurant.

---

### Global Menu Items

**`/api/global-items`**

View and manage menu items available across all restaurants.

**`/api/global-items/<int:pk>`**

Retrieve, update or delete a specific global menu item.

---

### Restaurant Menu Items

**`/api/restaurants/<int:id>/menu-items`**

View and manage menu items specific to a restaurant.

**`/api/restaurants/<int:id>/menu-items/<int:pk>`**

Retrieve, update or delete a specific menu item 
of a given restaurant.

---

### User Groups

**`/api/restaurants/<int:id>/groups/manager/users`**

Manage managers of a specific restaurant.

**`/api/restaurants/<int:id>/groups/delivery-crew/users`**

Manage delivery crew members of a specific restaurant.

---

### Cart

**`/api/restaurants/<int:id>/cart/menu-items`**

Manage the cart of a specific restaurant. Customers 
can add items, view and clear their cart.

---

### Orders

**`/api/restaurants/<int:id>/orders`**

Manage orders for a specific restaurant.

- **Customer** — can create and view their own orders
- **Delivery crew** — can view orders assigned to them
- **Manager** — can view and manage all orders

---

## 👤 Author

Exaucé KOUDISSA
GitHub : github.com/KOUDISSA
Email : delicatngongo@gmail.com
