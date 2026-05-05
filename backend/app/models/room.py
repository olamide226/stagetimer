"""Room data model."""

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Room(Base):
    """Room model for event management.

    Attributes:
        id: Primary key, auto-incrementing integer
        owner_id: Foreign key to User who owns this room
        name: Room name (1-200 characters)
        created_at: Timestamp when room was created
        updated_at: Timestamp when room was last updated
        owner: Relationship to User model
    """

    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    owner_id = Column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name = Column(String(200), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    # Relationship to User
    owner = relationship("User", backref="rooms")

    @staticmethod
    def validate_name(name: str) -> bool:
        """Validate room name length.

        Args:
            name: Room name to validate

        Returns:
            True if name is valid (1-200 characters), False otherwise
        """
        return 1 <= len(name.strip()) <= 200

    def __repr__(self) -> str:
        """String representation of Room."""
        return f"<Room(id={self.id}, name={self.name}, owner_id={self.owner_id})>"
