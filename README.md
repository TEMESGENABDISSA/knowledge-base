# Knowledge Base Development 

A multi-week backend development project focused on building a Knowledge Base system using PostgreSQL, Python, Django, database design, and backend development concepts.

This repository contains the projects and practical exercises completed throughout the bootcamp. Each week has its own directory to keep the work organized.

## Repository Structure

```text
knowledge-base/
│
├── README.md
├── .gitignore
│
├── week-1-knowledge-base/
│   ├── database/
│   │   ├── schema.sql
│   │   ├── seed.sql
│   │   ├── queries.sql
│   │   └── indexes.sql
│   ├── docs/
│   │   └── erd.png
│   ├── scripts/
│   │   └── connect_db.py
│   ├── .env.example
│   └── requirements.txt
│
├── week-2-django-knowledge-base/
│   ├── config/
│   ├── documents/
│   ├── static/
│   ├── templates/
│   ├── manage.py
│   ├── .env.example
│   └── requirements.txt
│
├── week-3-...
│
└── week-4-...
```

## Weekly Projects

### Week 1 — Knowledge Base Database

**Focus:** PostgreSQL, relational database design, SQL, and Python database connectivity.

The first week focused on designing and implementing a PostgreSQL database for managing support documentation.

**Features and concepts:**
- User management.
- Document management.
- Category management.
- Tag management.
- Primary keys and foreign keys.
- One-to-many and many-to-many relationships.
- Database normalization (3NF).
- SQL JOINs and aggregate queries.
- Database indexing and performance analysis.
- Python integration using Psycopg 3.

**Database tables:**

| Table | Purpose |
|---|---|
| users | Stores user information. |
| documents | Stores support documents. |
| categories | Organizes documents into categories. |
| tags | Stores reusable document tags. |
| document_tags | Connects documents and tags. |

**Entity Relationship Diagram (ERD)**

![Knowledge Base Entity Relationship Diagram](week-1-knowledge-base/docs/erd.png)

**Technologies:** Python, PostgreSQL, SQL, Psycopg 3, python-dotenv.

**Database name:** `knowledge_base_db`

#### Week 1 Setup

1. Create the PostgreSQL database:

```sql
CREATE DATABASE knowledge_base_db;
```

2. Open the Week 1 project directory:

```powershell
cd week-1-knowledge-base
```

3. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
pip install -r requirements.txt
```

5. Create a `.env` file using `.env.example` as a template and configure your PostgreSQL credentials.

6. Execute the SQL files in this order:

```text
database/schema.sql
database/seed.sql
```

7. Run the Python application:

```powershell
python scripts/connect_db.py
```

#### Database Performance Analysis

The project tested an index on the `user_id` column of the documents table.

| Measurement | Before Index | After Index |
|---|---:|---:|
| Scan Type | Sequential Scan | Sequential Scan |
| Execution Time | 0.036 ms | 0.052 ms |
| Matching Rows | 4 | 4 |

PostgreSQL continued using a sequential scan because the database contained only 20 documents. The index was created successfully, but it did not improve the measured execution time for this small dataset.

---

### Week 2 — Django Core & Models

**Focus:** Django project setup, PostgreSQL integration, Django applications, and database models.

The second week focuses on developing the Knowledge Base backend using Django and its ORM.

**Completed setup:**
- Created a Django project named `config`.
- Created a Django application named `documents`.
- Configured PostgreSQL database connectivity.
- Configured environment variables using `.env`.
- Registered the documents application.
- Created templates and static directories.
- Added project dependencies to `requirements.txt`.
- Configured `.gitignore` to exclude virtual environments and secrets.
- Verified Django configuration and database connectivity.

**Technologies:** Python, Django, PostgreSQL, Psycopg, python-dotenv.

**Database name:** `knowledge_base_api_db`

**Project entry point:** `manage.py`

Further Django models, migrations, administration, data seeding, ORM queries, query optimization, and debugging tasks are part of the Week 2 development work.

---

### Week 3 — Upcoming

Project details and completed tasks will be documented here when Week 3 begins.

### Week 4 — Upcoming

Project details and completed tasks will be documented here when Week 4 begins.

---

## Technologies Used Across the Bootcamp

- **Python:** Backend development and database integration.
- **PostgreSQL:** Relational database management.
- **SQL:** Database creation, manipulation, and querying.
- **Django:** Python web framework.
- **Django ORM:** Database interaction through Python models.
- **Psycopg 3:** PostgreSQL database adapter.
- **Git and GitHub:** Version control and project management.
- **Visual Studio Code:** Development environment.

## Security

- Never commit `.env` files or database passwords.
- Use `.env.example` as a configuration template.
- Keep virtual environments out of Git.
- Do not publish private credentials or secret keys.

## Repository Management

All weekly projects are maintained in this single GitHub repository.

Each week has its own directory, while this root README provides an overview of the complete bootcamp.

**GitHub Repository:** https://github.com/TEMESGENABDISSA/knowledge-base

---

*This repository documents the practical work, learning progress, and backend development projects completed throughout the bootcamp.*