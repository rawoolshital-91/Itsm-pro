# ITSM Pro

A production-ready **IT Service Management (ITSM)** application built with **Django**, **Django REST Framework**, **PostgreSQL**, and **Docker**.

The project demonstrates how a modern ITSM system can manage enterprise IT operations through Asset Management, Incident Management, Change Management, authentication, and REST APIs.

---

# Project Overview

ITSM Pro is designed as a portfolio-quality backend project that demonstrates real-world Django development practices.

The application includes:

- Web Interface (Django Templates)
- REST API (Django REST Framework)
- JWT Authentication
- PostgreSQL Database
- Dockerized Development Environment
- Swagger API Documentation

---

# Features

## Authentication

- Django Authentication
- Login
- Logout
- JWT Authentication for REST APIs

---

## Asset Management

- Add Assets
- View Assets
- Update Assets
- Delete Assets

Each asset stores:

- Hostname
- IP Address
- Vendor
- Model
- Status
- Location

---

## Incident Management

- Create Incident
- Update Incident
- Delete Incident
- Priority Tracking
- Status Tracking

---

## Change Management

- Create Change Request
- Update Change Request
- Delete Change Request
- Approval Status

---

## Dashboard

Displays high-level ITSM metrics including:

- Total Assets
- Total Incidents
- Total Changes

---

# REST API Features

Built using **Django REST Framework**.

Implemented using:

- ModelSerializer
- ModelViewSet
- DefaultRouter

Production API includes:

- CRUD Operations
- JWT Authentication
- Custom Permissions
- Search
- Filtering
- Ordering
- Pagination

---

# API Documentation

Interactive API documentation is available through Swagger.

```
/api/docs/
```

OpenAPI Schema

```
/api/schema/
```

---

# JWT Authentication

The API is secured using:

```
djangorestframework-simplejwt
```

Endpoints

```
POST /api/token/
```

Obtain Access Token

```
POST /api/token/refresh/
```

Refresh Access Token

---

# API Endpoints

## Assets API

```
GET     /v2/devices/
POST    /v2/devices/

GET     /v2/devices/{id}/
PUT     /v2/devices/{id}/
PATCH   /v2/devices/{id}/
DELETE  /v2/devices/{id}/
```

---

# Search

```
/v2/devices/?search=Cisco
```

---

# Filtering

```
/v2/devices/?vendor=Cisco
```

```
/v2/devices/?status=ACTIVE
```

---

# Ordering

Ascending

```
/v2/devices/?ordering=hostname
```

Descending

```
/v2/devices/?ordering=-hostname
```

---

# Pagination

```
/v2/devices/?page=2
```

---

# Tech Stack

## Backend

- Python 3
- Django 5
- Django REST Framework

## Database

- PostgreSQL

## Authentication

- JWT Authentication

## API Documentation

- Swagger (drf-spectacular)

## Filtering

- django-filter

## Frontend

- HTML5
- Bootstrap 5

## DevOps

- Docker
- Docker Compose

## Version Control

- Git
- GitHub

---

# Project Structure

```text
itsm-pro/
│
├── accounts/
├── assets/
│   ├── api_views.py
│   ├── serializers.py
│   ├── permissions.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── incidents/
├── changes/
├── dashboard/
├── common/
├── config/
├── templates/
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── manage.py
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/rawoolshital-91/Itsm-pro.git

cd Itsm-pro
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Start PostgreSQL

```bash
docker-compose up -d
```

---

## Apply Migrations

```bash
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run Development Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

## 📸 Screenshots

### 🔐 Login

![Login](screenshots/login.png)

---

### 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

---

### 💻 Asset Management

![Assets](screenshots/assets.png)

---

### 🚨 Incident Management

![Incidents](screenshots/incidents.png)

---

### 🔄 Change Management

![Changes](screenshots/changes.png)
---

# Learning Outcomes

This project demonstrates practical knowledge of:

- Django Multi-App Architecture
- Django ORM
- CRUD Operations
- Authentication
- ModelSerializer
- ModelViewSet
- Django REST Framework
- JWT Authentication
- REST API Design
- PostgreSQL Integration
- Docker Development
- Search
- Filtering
- Ordering
- Pagination
- Swagger Documentation

---

# Future Improvements

- Role-based User Management
- Audit Logs
- Email Notifications
- Celery Background Tasks
- Redis Caching
- File Attachments
- API Rate Limiting
- CI/CD Pipeline
- Deployment on Render/AWS

---

# Author

**Shital Rawool**

GitHub

https://github.com/rawoolshital-91

---

# License

This project is intended for learning, portfolio, and interview demonstration purposes.
