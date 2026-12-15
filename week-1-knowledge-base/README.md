# Week 1: Knowledge Base Database

## Overview

This project is part of the Backend Development Bootcamp. It focuses on designing and implementing a relational database for a Knowledge Base application using PostgreSQL.

The database stores users, categories, tags, and documents, and supports relationships between these entities.

## Technologies

- PostgreSQL 19
- Python 3.13
- psycopg
- python-dotenv
- pgAdmin 4

## Project Structure

```text
week-1-knowledge-base/
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   ├── queries.sql
│   └── indexes.sql
├── docs/
│   └── erd.png
├── scripts/
│   └── connect_db.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Database Setup

The PostgreSQL database is named:

`knowledge_base_db`

Create the database using pgAdmin or PostgreSQL:

```sql
CREATE DATABASE knowledge_base_db;
```

Connect to the database and execute the SQL files in this order:

1. `database/schema.sql` — creates the database tables and relationships.
2. `database/seed.sql` — inserts sample data.
3. `database/queries.sql` — contains practice SQL queries.
4. `database/indexes.sql` — creates indexes for query optimization.

## Database Tables

The project includes five main tables:

- **users** — stores user information.
- **categories** — organizes documents into categories.
- **tags** — stores reusable document tags.
- **documents** — stores knowledge base articles.
- **document_tags** — connects documents and tags through a many-to-many relationship.

## Entity Relationship Diagram

The database design is documented in:

`docs/erd.png`

![Database ERD](docs/erd.png)

## Python Database Connection

The `scripts/connect_db.py` file demonstrates how to connect Python to PostgreSQL using psycopg.

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your local environment using `.env.example` as a reference. Create a `.env` file with your own database credentials.

Do not commit `.env` or share database passwords.

## Learning Outcomes

- Relational database design.
- Primary keys and foreign keys.
- One-to-many and many-to-many relationships.
- SQL table creation and data insertion.
- Writing SQL queries.
- Database indexing and query optimization.
- Connecting Python applications to PostgreSQL.

## Status

**Week 1: Completed.**

The database schema, sample data, SQL practice queries, indexes, ERD, and Python connection script are included in this project.