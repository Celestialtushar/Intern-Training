#!/usr/bin/env python3
"""
Quick Start Guide for Day 3 Database Migration

This script helps you get started with the new SQLAlchemy-based database setup.
"""

import os
import sys
from pathlib import Path

# Configuration
ENV_TEMPLATE = """APP_NAME=Task Management API
APP_VERSION=1.0.0
DEBUG=False
HOST=127.0.0.1
PORT=8000
LOG_LEVEL=INFO
DATABASE_URL=postgresql://postgres:password@localhost:5432/postgres
"""

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = [
        'fastapi',
        'sqlalchemy',
        'psycopg2',
        'alembic',
        'pydantic',
    ]
    
    print("🔍 Checking dependencies...")
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (MISSING)")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("   Run: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies satisfied!\n")
    return True


def check_env():
    """Check if .env file exists and has DATABASE_URL"""
    env_path = Path(".env")
    
    print("🔍 Checking .env configuration...")
    if not env_path.exists():
        print("  ⚠️  .env file not found")
        print("  📝 Creating .env with template...")
        with open(env_path, "w") as f:
            f.write(ENV_TEMPLATE)
        print(f"  ✓ Created .env - please update DATABASE_URL")
        return False
    else:
        with open(env_path) as f:
            content = f.read()
        if "DATABASE_URL" in content:
            print("  ✓ .env file exists with DATABASE_URL")
            # Check if it's a placeholder
            if "password@localhost" in content or "password@host" in content:
                print("  ⚠️  DATABASE_URL appears to be a placeholder")
                print("     Update it with your actual PostgreSQL credentials")
        else:
            print("  ⚠️  DATABASE_URL not found in .env")
        return True


def check_database_structure():
    """Check if database migration files exist"""
    print("\n🔍 Checking Alembic migrations...")
    
    files_to_check = [
        "alembic/env.py",
        "alembic.ini",
        "alembic/versions/001_initial_schema.py",
    ]
    
    all_exist = True
    for file_path in files_to_check:
        if Path(file_path).exists():
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} (MISSING)")
            all_exist = False
    
    if all_exist:
        print("  ✓ All migration files present")
    
    return all_exist


def suggest_next_steps():
    """Print next steps"""
    print("\n📋 Next Steps:\n")
    print("1. Update .env with your PostgreSQL credentials:")
    print("   DATABASE_URL=postgresql://user:password@localhost:5432/dbname\n")
    
    print("2. Install dependencies:")
    print("   pip install -r requirements.txt\n")
    
    print("3. Apply database migrations:")
    print("   alembic upgrade head\n")
    
    print("4. Run the application:")
    print("   uvicorn task_management.main:app --reload\n")
    
    print("5. Test the background task:")
    print("   curl -X POST 'http://localhost:8000/tasks?owner=testuser' \\")
    print("     -H 'Content-Type: application/json' \\")
    print("     -d '{\"title\": \"Test Task\", \"priority\": \"high\"}'\n")
    
    print("6. Check notifications log:")
    print("   cat task_management/notifications.log\n")


def main():
    """Run all checks"""
    print("=" * 60)
    print("Day 3: Database Migration - Quick Start")
    print("=" * 60 + "\n")
    
    # Change to project directory if needed
    if not Path("task_management").exists():
        print("❌ Error: Run this script from the project root directory")
        sys.exit(1)
    
    check_env()
    check_database_structure()
    
    if not check_dependencies():
        sys.exit(1)
    
    suggest_next_steps()
    print("=" * 60)
    print("Ready to start! 🚀")
    print("=" * 60)


if __name__ == "__main__":
    main()
