"""Tests for application configuration."""
import pytest
from app.config import Settings


def test_settings_defaults():
    """Test that settings have correct default values."""
    settings = Settings()
    assert settings.APP_NAME == "StagePresenter"
    assert settings.APP_VERSION == "1.0.0"
    assert settings.DEBUG == True
    assert settings.ALGORITHM == "HS256"
    assert settings.ACCESS_TOKEN_EXPIRE_MINUTES == 10080  # 7 days


def test_settings_database_url():
    """Test database URL configuration."""
    settings = Settings()
    assert settings.DATABASE_URL is not None
    assert isinstance(settings.DATABASE_URL, str)


def test_settings_allowed_origins():
    """Test CORS allowed origins configuration."""
    settings = Settings()
    assert isinstance(settings.ALLOWED_ORIGINS, list)
    assert len(settings.ALLOWED_ORIGINS) > 0
