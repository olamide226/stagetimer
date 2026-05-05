"""Pytest configuration and shared fixtures for all tests."""

import os

# Set test environment variables before any app imports
# This must happen before importing any app modules to ensure proper test configuration
os.environ["DEBUG"] = "True"
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-secret-key-for-testing-only"
os.environ["REDIS_URL"] = "redis://localhost:6379"

# ruff: noqa: E402
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.password import PasswordService
from app.database import Base
from app.models.user import User

# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test.

    This fixture ensures test isolation by creating all tables before each test
    and dropping them after the test completes.
    """
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def test_user(db_session):
    """Create a test user in the database.

    Returns a User object that can be used for authentication in tests.
    """
    user = User(
        email="test@example.com", password_hash=PasswordService.hash_password("testpassword123")
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture(scope="function")
def another_user(db_session):
    """Create another test user for authorization testing.

    Used to test scenarios where a user tries to access another user's resources.
    """
    user = User(
        email="another@example.com", password_hash=PasswordService.hash_password("password456")
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user
