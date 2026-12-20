# Week 2: Django Knowledge Base API

## Overview

This project is part of the Backend Development Bootcamp. It builds on the Week 1 PostgreSQL database project by developing a Knowledge Base application using Django and PostgreSQL.

The project demonstrates Django project architecture, database modeling, migrations, Django Admin, sample data generation, ORM operations, query optimization, and SQL query analysis.

## Technologies

- Python 3.13
- Django 5.2.20
- PostgreSQL 19
- psycopg 3.3.10
- django-debug-toolbar 9.0.0
- python-dotenv

## Features and Completed Tasks

### 1. Django Project Setup
- Initialized the Django project and `documents` application.
- Configured PostgreSQL database connectivity.
- Configured environment variables.
- Prepared static and template directories.

### 2. Database Models
Implemented three Django models:
- **Category:** Stores document categories.
- **Tag:** Stores document tags.
- **Document:** Stores document content and related information.

The models include foreign-key and many-to-many relationships.

### 3. Database Migrations
- Created and applied database migrations.
- Created the database tables from Django models.

### 4. Django Admin
- Registered Category, Tag, and Document models.
- Configured admin display and management options.

### 5. Sample Data Generation
Created a custom Django management command:

`python manage.py seed_data`

The command generates sample users, categories, tags, and documents.

Verified sample data:
- 5 users
- 5 categories
- 10 tags
- 1,000 documents
- 500 published documents
- 500 unpublished documents

### 6. Django ORM Practice
Created `documents/orm_practice.py` to practice:
- Retrieving all documents.
- Filtering published and unpublished documents.
- Searching document titles.
- Ordering and limiting query results.
- Filtering by category and views.
- Counting and aggregating records.
- Using Q and F expressions.

### 7. Query Optimization
Created `documents/query_optimization.py` to demonstrate:
- `select_related()`
- `prefetch_related()`
- Identifying and reducing N+1 query problems.
- Comparing database query counts.

Results from the 10-document comparison:
- Normal author retrieval: 11 queries.
- Optimized author retrieval: 1 query.
- Normal tag retrieval: 11 queries.
- Optimized tag retrieval: 2 queries.

See [Task 7: Query Optimization Report](docs/TASK_7_QUERY_OPTIMIZATION.md).

### 8. Django Debug Toolbar
Installed and configured Django Debug Toolbar to inspect SQL queries and analyze application performance.

Compared the document listing pages:

| Measurement | Before Optimization | After Optimization |
|---|---:|---:|
| SQL Queries | 31 | 2 |
| Execution Time | 59.72 ms | 18.54 ms |

The observed query count reduction was approximately 93.55%. Execution times can vary between requests and environments.

Screenshots are available in `docs/screenshots/`.

See [Task 8: Debug Toolbar Report](docs/TASK_8_DEBUG_TOOLBAR.md).

## Project Structure

```text
week-2-django-knowledge-base/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── documents/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── orm_practice.py
│   ├── query_optimization.py
│   └── tests.py
├── docs/
│   ├── TASK_7_QUERY_OPTIMIZATION.md
│   ├── TASK_8_DEBUG_TOOLBAR.md
│   └── screenshots/
├── static/
├── templates/
│   └── documents/
│       └── document_list.html
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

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

Create a local `.env` file using `.env.example` as a template.

Set your own Django secret key and PostgreSQL credentials.

**Important:** Never commit `.env` or expose database passwords or secret keys.

### 5. Create the PostgreSQL database

Create a PostgreSQL database named:

`knowledge_base_api_db`

Make sure PostgreSQL is running and the credentials in `.env` are correct.

### 6. Apply migrations

```powershell
python manage.py migrate
```

### 7. Generate sample data

```powershell
python manage.py seed_data
```

### 8. Create an admin account

```powershell
python manage.py createsuperuser
```

### 9. Check the project

```powershell
python manage.py check
```

### 10. Start the development server

```powershell
python manage.py runserver
```

## Application URLs

With the development server running:

- Document list: `http://127.0.0.1:8000/documents/`
- Optimized document list: `http://127.0.0.1:8000/documents/optimized/`
- Django Admin: `http://127.0.0.1:8000/admin/`

Django Debug Toolbar is available in development mode when configured correctly.

## Running the Practice Scripts

Run the ORM practice script:

```powershell
python manage.py shell -c "exec(open('documents/orm_practice.py').read())"
```

Run the query optimization comparison:

```powershell
python manage.py shell -c "exec(open('documents/query_optimization.py').read())"
```

## Learning Objectives

- Understand Django project architecture.
- Create and manage Django models.
- Connect Django to PostgreSQL.
- Work with database migrations.
- Manage records through Django Admin.
- Generate sample data using custom management commands.
- Perform database operations using Django ORM.
- Understand and solve N+1 query problems.
- Analyze SQL queries using Django Debug Toolbar.

## Documentation

- [Task 7: Query Optimization Report](docs/TASK_7_QUERY_OPTIMIZATION.md)
- [Task 8: Debug Toolbar Report](docs/TASK_8_DEBUG_TOOLBAR.md)
- [Before and after optimization screenshots](docs/screenshots/)

## Status

**Week 2: All 8 planned assignment tasks completed.**

The project demonstrates Django fundamentals, PostgreSQL integration, ORM operations, and database query optimization.
