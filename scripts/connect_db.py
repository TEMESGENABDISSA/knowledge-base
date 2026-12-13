
from pathlib import Path
import os
import psycopg
from dotenv import load_dotenv

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from the .env file
load_dotenv(BASE_DIR / ".env")

# Locate the SQL queries file
QUERIES_FILE = BASE_DIR / "database" / "queries.sql"

# Read database configuration
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def read_sql_file():
    """Read SQL queries from the queries.sql file."""

    return QUERIES_FILE.read_text(encoding="utf-8")


def get_query_three():
    """Extract Query 3 from the SQL file."""

    sql_content = read_sql_file()

    query = sql_content.split(
        "-- QUERY 3: Count documents per category"
    )[1].split(
        "-- QUERY 4:"
    )[0]

    return query.strip()


def connect_to_database():
    """Connect to PostgreSQL and display document counts per category."""

    connection = None
    cursor = None

    try:
        # Establish a connection to PostgreSQL
        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        print("Successfully connected to PostgreSQL!")

        # Create a cursor to execute SQL commands
        cursor = connection.cursor()

        # Read Query 3 from the SQL file
        query = get_query_three()

        # Execute the query
        cursor.execute(query)

        # Retrieve all rows returned by the query
        results = cursor.fetchall()

        # Display the query results
        print("\nDocument Count Per Category:")

        for row in results:
            print(
                f"Category: {row[0]} | "
                f"Total Documents: {row[1]}"
            )

    except (psycopg.Error, OSError, IndexError) as error:
        print("Database or SQL file error:", error)

    finally:
        # Close the cursor if it was created
        if cursor is not None:
            cursor.close()

        # Close the database connection
        if connection is not None:
            connection.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    connect_to_database()
