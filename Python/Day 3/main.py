import os
import psycopg2
from psycopg2 import sql, errors
from dotenv import load_dotenv


def run_raw_query():
    # Load environment variables
    load_dotenv()
    db_url = os.getenv("DATABASE_URL")

    if not db_url:
        print("DATABASE_URL not found in .env file")
        return

    conn = None
    cursor = None

    try:
        # Connect to database
        conn = psycopg2.connect(db_url)
        cursor = conn.cursor()

        print("Connected to Supabase successfully!\n")

        # Safe query (no string concatenation)
        query = sql.SQL("SELECT * FROM customer LIMIT %s;")
        cursor.execute(query, (5,))

        rows = cursor.fetchall()

        print("Users (raw SQL):\n")

        for row in rows:
            print(row)

        print(f"\nRows fetched: {len(rows)}")

    except errors.UndefinedTable:
        print("Error: 'users' table does not exist.")

    except Exception as e:
        print(f"Database error: {e}")

    finally:
        # Always close resources
        if cursor:
            cursor.close()
        if conn:
            conn.close()
            print("\nConnection closed.")


if __name__ == "__main__":
    run_raw_query()