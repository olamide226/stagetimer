"""Tests for database configuration."""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db


def test_database_base_metadata():
    """Test that Base metadata is properly initialized."""
    assert Base.metadata is not None


def test_get_db_dependency():
    """Test the get_db dependency function."""
    db_generator = get_db()
    db = next(db_generator)
    assert db is not None
    # Clean up
    try:
        next(db_generator)
    except StopIteration:
        pass


def test_sqlite_connection():
    """Test SQLite database connection."""
    # Create a test database engine
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )
    
    # Create session factory
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Test session creation
    db = TestSessionLocal()
    assert db is not None
    db.close()
