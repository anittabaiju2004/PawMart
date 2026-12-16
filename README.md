# PawMart

PawMart is a Django web application with a home page, an About page, and user registration. Registration details and profile pictures are stored in MySQL; passwords are stored as Django password hashes. The app can send a welcome email after registration.

## Requirements

- Python 3.10 or later
- MySQL Server
- pip

## Setup (Windows PowerShell)

From the project root:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create the database configured by the project:

```sql
CREATE DATABASE db_pawmart;
```

The current MySQL connection settings are in `PawMart/settings.py` (`localhost:3306`, user `root`, and an empty password by default). Update them there if your local MySQL setup differs.

Create a `.env` file in the project root with the Gmail SMTP credentials used by Django:

```env
EMAIL_HOST_USER=your-address@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password
```

Use a Gmail App Password if using Gmail SMTP. These settings are read at startup; configure them before running Django.

Apply migrations and start the development server:

```powershell
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser. The registration page is at <http://127.0.0.1:8000/register/>.

## Main routes

- `/` — Home
- `/about/` — About PawMart
- `/register/` — Create an account
- `/admin/` — Django admin

## Project layout

- `PawMart/` — Django project settings and URL configuration
- `Pawmartapp/` — Application views, models, migrations, templates, and static assets
- `media/profile_pic/` — Uploaded profile pictures (created as needed)

## Development and security

This project is configured for local development. Before deploying it, set a private `SECRET_KEY`, disable `DEBUG`, configure `ALLOWED_HOSTS`, and use secure database and email credentials. Do not commit `.env` files or real credentials.
