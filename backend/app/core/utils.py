"""Core utilities for the application."""


def generate_id() -> str:
    """Generate a unique ID."""
    import uuid

    return str(uuid.uuid4())
