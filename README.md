# Little Lemon Web Application

A restaurant web application and REST API for Little Lemon, built with Django and Django REST Framework. It serves static restaurant pages and provides API endpoints for managing menu items and table bookings, with token-based authentication provided by Djoser and Django REST Framework.

## Features

- Static pages for the restaurant home, about and booking pages
- Menu item API with create, read, update and delete operations
- Table booking API with create, read, update and delete operations
- User registration and token login/logout with Djoser
- Token authentication for protected API endpoints
- Unit tests for models and views

## Tech Stack

- Python
- Django
- Django REST Framework
- Djoser
- MySQL (configured in `settings.py`)
- HTML templates and static files

Exact package versions are not pinned in this repository; `littlelemonproject/requirements.txt` lists the packages the project needs.

## Setup and Running Locally

Prerequisites: Python and a running MySQL server.

1. Clone the repository and move into the Django project folder:

   ```bash
   git clone https://github.com/Bdjdb882/Little_lemon_project.git
   cd Little_lemon_project/littlelemonproject
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create the MySQL database (the default database name in `settings.py` is `LittleLemon`):

   ```sql
   CREATE DATABASE LittleLemon;
   ```

5. Set environment variables for secrets and database access. Never commit real secrets or a `.env` file:

   ```bash
   export DJANGO_SECRET_KEY="your-secret-key"
   export DJANGO_DEBUG="True"
   export DB_NAME="LittleLemon"
   export DB_USER="root"
   export DB_PASSWORD="your-database-password"
   export DB_HOST="127.0.0.1"
   export DB_PORT="3306"
   ```

6. Apply migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

7. Open <http://127.0.0.1:8000/restaurant/> in your browser.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/restaurant/` | Restaurant home page |
| GET | `/restaurant/about/` | About page |
| GET | `/restaurant/book/` | Booking page |
| GET, POST | `/restaurant/menu/items/` | List menu items or create a menu item |
| GET, PUT, DELETE | `/restaurant/menu/items/<id>/` | Retrieve, update or delete one menu item |
| GET, POST | `/restaurant/booking/tables/` | List bookings or create a booking |
| GET, PUT, DELETE | `/restaurant/booking/tables/<id>/` | Retrieve, update or delete one booking |
| GET | `/admin/` | Django admin |

## Authentication

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/auth/users/` | Register a new user |
| POST | `/auth/token/login/` | Log in and obtain an authentication token |
| POST | `/auth/token/logout/` | Log out and invalidate the token |
| POST | `/restaurant/api-token-auth/` | Obtain a token using Django REST Framework token authentication |

Send the token in the `Authorization` header when calling protected endpoints:

```http
Authorization: Token <your-token>
```

## Tests

From the `littlelemonproject/` folder, run:

```bash
python manage.py test
```

The test suite lives in `littlelemonproject/tests/` and covers models (`test_models.py`) and views (`test_views.py`).
