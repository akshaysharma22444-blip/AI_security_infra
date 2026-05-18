"""
db.py

Database initialization for SentinelAI.

Purpose:
Provide centralized database connectivity.

Why important?

Enterprise systems require:
- Audit persistence
- Workflow tracking
- Governance history
- Security event retention

For hackathon simplicity:
SQLite is used.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./sentinel.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    """
    Dependency-injected DB session.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
