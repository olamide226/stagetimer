"""Segment data model."""

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Segment(Base):
    """Segment model for run-of-show management.

    Attributes:
        id: Primary key, auto-incrementing integer
        room_id: Foreign key to Room this segment belongs to
        title: Segment title (1-200 characters)
        duration_seconds: Duration in seconds (null for count-up, >= 0 for countdown)
        lyrics: Lyrics or script text (max 5000 characters)
        notes: Internal notes (max 1000 characters)
        position: Order position in the segment list (0-indexed)
        created_at: Timestamp when segment was created
        updated_at: Timestamp when segment was last updated
        room: Relationship to Room model
    """

    __tablename__ = "segments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    room_id = Column(
        Integer, ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False, index=True
    )
    title = Column(String(200), nullable=False)
    duration_seconds = Column(Integer, nullable=True)  # null = count-up timer
    lyrics = Column(Text, nullable=True)  # max 5000 chars validated in service
    notes = Column(Text, nullable=True)  # max 1000 chars validated in service
    position = Column(Integer, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    # Relationship to Room
    room = relationship("Room", backref="segments")

    @staticmethod
    def validate_title(title: str) -> bool:
        """Validate segment title length.

        Args:
            title: Segment title to validate

        Returns:
            True if title is valid (1-200 characters), False otherwise
        """
        return 1 <= len(title.strip()) <= 200

    @staticmethod
    def validate_duration(duration_seconds: int | None) -> bool:
        """Validate segment duration.

        Args:
            duration_seconds: Duration in seconds (None for count-up)

        Returns:
            True if duration is valid (None or >= 0), False otherwise
        """
        return duration_seconds is None or duration_seconds >= 0

    @staticmethod
    def validate_lyrics(lyrics: str | None) -> bool:
        """Validate lyrics length.

        Args:
            lyrics: Lyrics text to validate

        Returns:
            True if lyrics is valid (None or <= 5000 characters), False otherwise
        """
        return lyrics is None or len(lyrics) <= 5000

    @staticmethod
    def validate_notes(notes: str | None) -> bool:
        """Validate notes length.

        Args:
            notes: Notes text to validate

        Returns:
            True if notes is valid (None or <= 1000 characters), False otherwise
        """
        return notes is None or len(notes) <= 1000

    def __repr__(self) -> str:
        """String representation of Segment."""
        return f"<Segment(id={self.id}, title={self.title}, room_id={self.room_id}, position={self.position})>"
