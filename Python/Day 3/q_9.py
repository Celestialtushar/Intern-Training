from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DATABASE_URL = ""


# Create engine with connection pool configuration
engine = create_engine(
    DATABASE_URL,

    pool_size=5,        # Base number of persistent connections kept open
    max_overflow=10,    # Extra temporary connections allowed beyond pool_size
    pool_timeout=30,    # Wait time (seconds) before giving up on getting a connection
    pool_recycle=1800,  # Recycle connections after 30 mins (avoid stale connections)
    pool_pre_ping=True  # Checks connection health before using (important for Supabase)
)


Session = sessionmaker(bind=engine)


# Open multiple sessions and monitor pool
sessions = []

for i in range(3):
    s = Session()
    
    # Force connection checkout from pool
    s.execute(text("SELECT 1"))
    
    sessions.append(s)
    
    print(f"After opening session {i+1}: {engine.pool.status()}")


# Close all sessions properly
for s in sessions:
    s.close()

print(f"\nAfter closing all: {engine.pool.status()}")