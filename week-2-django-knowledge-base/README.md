# Week 2: Django Knowledge Base API

## Overview

This project is part of the Backend Development Bootcamp. It builds on the Week 1 PostgreSQL database project by introducing Django and preparing a backend application for a Knowledge Base API.

The application uses Django with PostgreSQL as its database.

## Technologies

- Python 3.13
- Django 5.2
- PostgreSQL 19
- psycopg
- python-dotenv

## Project Structure

```text
week-2-django-knowledge-base/
├── config/
├── documents/
├── static/
├── templates/
├── manage.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Database Configuration

The PostgreSQL database is named:

`knowledge_base_api_db`

The application uses environment variables for database configuration and Django settings.

Create a local `.env` file based on `.env.example` and provide your own credentials.

**Important:** Never commit `.env` or expose database passwords or secret keys.

## Installation and Setup

### 1. Navigate to the project

```powershell
cd week-2-django-knowledge-base
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create `.env` using `.env.example` as a template.

### 5. Check the Django project

```powershell
python manage.py check
```

### 6. Apply database migrations

```powershell
python manage.py migrate
```

## Current Progress

### Completed

- Django project initialized.
- `documents` application created.
- PostgreSQL database created and configured.
- Environment variables configured.
- Static and templates directories prepared.
- Dependencies documented in `requirements.txt`.
- Django system check passed.
- PostgreSQL connection tested successfully.

### Remaining Tasks

- Create Category, Tag, and Document models.
- Generate and apply migrations.
- Register models in Django Admin.
- Create sample data.
- Practice Django ORM queries.
- Optimize database queries.
- Configure Django Debug Toolbar.
- Complete testing and documentation.

## Learning Objectives

- Understand Django project architecture.
- Build Django models.
- Connect Django to PostgreSQL.
- Work with migrations.
- Use Django Admin.
- Perform database operations using Django ORM.
- Optimize database queries.

## Status

**Week 2: In Progress.**