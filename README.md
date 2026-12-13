# Knowledge Base Database

## 1. Project Overview

The Knowledge Base Database is a PostgreSQL-based database system designed to organize and manage support documentation.

It allows users to store documents, organize them into categories, and assign multiple tags to each document. The database also supports analytical queries that help retrieve useful information, such as the number of documents in each category and the most frequently used tags.

A Python application connects to the PostgreSQL database and executes SQL queries to retrieve and display information.

## 2. Project Features

- **User Management:** Stores user information, including names and email addresses.
- **Document Management:** Stores support documents with titles, content, authors, and categories.
- **Category Management:** Organizes documents into different categories.
- **Tag Management:** Allows documents to have multiple tags.
- **Relational Database Design:** Uses primary keys, foreign keys, constraints, and a many-to-many relationship.
- **Analytical Queries:** Uses SQL JOINs, aggregate functions, GROUP BY, and HAVING.
- **Database Indexing:** Demonstrates indexing and query performance analysis using EXPLAIN ANALYZE.
- **Python Integration:** Connects Python to PostgreSQL and displays query results.

## 3. Database Design

The database contains five relational tables designed to organize users, documents, categories, and tags.

### Entity Relationship Diagram (ERD)

The following diagram illustrates the database tables and their relationships.

![Knowledge Base Entity Relationship Diagram](docs/erd.png)

### Database Tables

| Table | Description |
|---|---|
| `users` | Stores user information, including full name and email. |
| `documents` | Stores document titles, content, authors, and categories. |
| `categories` | Stores document categories. |
| `tags` | Stores reusable tags for organizing documents. |
| `document_tags` | Junction table that connects documents and tags. |

### Table Relationships

1. **Users to Documents:** One-to-Many (1:N). One user can create multiple documents.
2. **Categories to Documents:** One-to-Many (1:N). One category can contain multiple documents.
3. **Documents to Tags:** Many-to-Many (M:N). A document can have multiple tags, and a tag can be assigned to multiple documents. The `document_tags` table manages this relationship.

### Database Normalization

The database follows Third Normal Form (3NF):

- Each table has a primary key.
- Each column stores information about its table's entity.
- User, category, and tag information are stored separately.
- The many-to-many relationship is handled through the `document_tags` junction table.
- Non-key attributes depend on their table's primary key.

## 4. Database Setup

Follow these steps to set up the project on a Windows computer.

### Requirements

- Python 3.10 or later
- PostgreSQL
- Git
- Visual Studio Code (recommended)

### Clone the Repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd week-1-knowledge-base
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Create the Database

Open PostgreSQL using pgAdmin or the PostgreSQL command line and create a database named:

```sql
CREATE DATABASE knowledge_base_db;
```

Connect to the newly created `knowledge_base_db` database before executing the SQL files.

### Install Python Dependencies

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root directory and configure your PostgreSQL connection:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=knowledge_base_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your PostgreSQL password.

**Security:** Never commit the `.env` file or your actual database password to GitHub. Use `.env.example` as a template.

### Create Database Tables

Execute the following SQL file against `knowledge_base_db`:

```text
database/schema.sql
```

This creates the five database tables, including primary keys, foreign keys, and constraints.

### Insert Sample Data

After creating the tables, execute:

```text
database/seed.sql
```

This inserts sample users, categories, tags, documents, and document-tag relationships.

## 5. SQL Queries

The project includes five analytical queries in `database/queries.sql`.

| Query | Description | SQL Concepts |
|---|---|---|
| Query 1 | Displays documents with their associated tags. | JOIN |
| Query 2 | Displays documents with their categories. | JOIN |
| Query 3 | Counts the number of documents in each category. | LEFT JOIN, COUNT, GROUP BY |
| Query 4 | Finds categories containing at least four documents. | LEFT JOIN, COUNT, GROUP BY, HAVING |
| Query 5 | Finds the most frequently used tags. | LEFT JOIN, COUNT, GROUP BY, ORDER BY |

These queries demonstrate relational data retrieval, aggregation, and filtering of grouped results.

## 6. Database Indexing and Performance Analysis

Database indexing was implemented to demonstrate how indexes can help improve query performance.

### Test Query

The following query retrieves documents created by a particular user:

```sql
EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE user_id = 3;
```

### Create Index

An index was created on the `user_id` column:

```sql
CREATE INDEX IF NOT EXISTS idx_documents_user_id
ON documents(user_id);
```

### Performance Results

The query was tested before and after creating the index.

| Measurement | Before Index | After Index |
|---|---:|---:|
| Scan Type | Sequential Scan | Sequential Scan |
| Execution Time | 0.036 ms | 0.052 ms |
| Matching Rows | 4 | 4 |

### Analysis

PostgreSQL continued using a Sequential Scan after the index was created because the `documents` table contains only 20 rows.

For a small table, scanning all rows can be more efficient than accessing an index.

The measured execution time increased from 0.036 ms to 0.052 ms. This small difference does not demonstrate a performance improvement.

### Conclusion

The index was successfully created, but it did not improve the measured execution time for this small dataset.

With a larger dataset, the index may help PostgreSQL retrieve documents more efficiently when filtering by `user_id`.

The SQL statements and performance analysis are available in `database/indexes.sql`.

## 7. Running the Python Application

The Python application connects to PostgreSQL using the `psycopg` library and loads database configuration from the `.env` file using `python-dotenv`.

To run the application:

```powershell
python scripts/connect_db.py
```

The application connects to the database, executes the third analytical query, and displays the number of documents in each category.

Example output:

```text
Successfully connected to PostgreSQL!

Document Count Per Category:
Category: Security | Total Documents: 5
Category: Installation Guides | Total Documents: 4
Category: Technical Support | Total Documents: 4
Category: Account Management | Total Documents: 4
Category: Troubleshooting | Total Documents: 3

Database connection closed.
```

The application also handles database and SQL file errors and closes the database connection after execution.

## 8. Project Structure

```text
week-1-knowledge-base/
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   ├── queries.sql
│   └── indexes.sql
│
├── docs/
│   └── erd.png
│
├── scripts/
│   └── connect_db.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** The `.env` file contains private database credentials and must not be committed to GitHub.

## 9. Technologies Used

- **Python:** Application development and database connectivity.
- **PostgreSQL:** Relational database management system.
- **SQL:** Database creation, data manipulation, and analytical queries.
- **Psycopg 3:** Python PostgreSQL database adapter.
- **Python-dotenv:** Environment variable management.
- **Git and GitHub:** Version control and project collaboration.
- **Visual Studio Code:** Development environment.