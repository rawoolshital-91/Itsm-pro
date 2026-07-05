# ITSM Pro

A Django-based **IT Service Management (ITSM)** application that demonstrates the core ITIL modules using a modern Django architecture.

## Features

- User Authentication (Login/Logout)
- Dashboard
- Asset Management (CRUD)
- Incident Management (CRUD)
- Change Management (CRUD)
- Bootstrap 5 Responsive UI
- PostgreSQL Database
- Docker Compose for local development
- Django Messages Framework
- Django Admin

---

## Tech Stack

- Python 3
- Django 5
- PostgreSQL
- Docker & Docker Compose
- Bootstrap 5
- HTML
- Git & GitHub

---

## Project Structure

```text
itsm-pro/
├── accounts/
├── assets/
├── incidents/
├── changes/
├── dashboard/
├── common/
├── config/
├── templates/
├── docker-compose.yml
├── requirements.txt
└── manage.py
```

---

## Modules

### Dashboard
- Displays total assets
- Displays open incidents
- Displays pending change requests

### Assets
- Add, View, Update and Delete network devices.

### Incidents
- Create, Update and Delete incidents.
- Track incident priority and status.

### Changes
- Create, Update and Delete change requests.
- Track approval status.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/rawoolshital-91/Itsm-pro.git
cd Itsm-pro
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start PostgreSQL

```bash
docker-compose up -d
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## Screenshots

Add screenshots for:

- Login
- Dashboard
- Assets
- Incidents
- Changes

---

## Future Enhancements

- Django REST Framework
- Role-Based Access
- Email Notifications
- Search & Filtering
- Pagination
- Audit Logs

---

## Learning Objectives

This project demonstrates:

- Django Multi-App Architecture
- Function-Based Views
- Django ORM
- ModelForms
- Authentication
- CRUD Operations
- Template Inheritance
- PostgreSQL Integration
- Docker Development

---

## Author

**Shital Rawool**

GitHub: https://github.com/rawoolshital-91

---

## License

This project is for learning, portfolio, and interview demonstration purposes.
