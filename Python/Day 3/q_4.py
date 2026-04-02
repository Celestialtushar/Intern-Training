import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import urlparse, urlunparse

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in .env file")

# 🔹 Helper to mask password in URL
def mask_db_url(db_url: str) -> str:
    parsed = urlparse(db_url)

    # Replace password with ***
    if parsed.password:
        netloc = f"{parsed.username}:***@{parsed.hostname}:{parsed.port}"
    else:
        netloc = parsed.netloc

    return urlunparse(parsed._replace(netloc=netloc))


# 🔹 Create Engine
engine = create_engine(
    DATABASE_URL,
    echo=False  # required
)

print(f"Engine created: {mask_db_url(DATABASE_URL)}")


# 🔹 Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

print("Session factory ready.")


# 🔹 Base for ORM models
Base = declarative_base()


# 🔹 Connection Verification
def verify_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            value = result.scalar()

            print(f"Connection verified: SELECT 1 returned {value}")
            print("Database connection successful!")

    except Exception as e:
        print("Database connection failed!")
        print(f"Error: {e}")


if __name__ == "__main__":
    verify_connection()