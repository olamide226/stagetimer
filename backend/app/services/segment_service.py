"""Segment service for CRUD operations and reordering."""

from sqlalchemy.orm import Session

from app.core.exceptions import (
    RoomNotFoundError,
    ValidationError,
)
from app.models.segment import Segment
from app.models.room import Room


class SegmentNotFoundError(Exception):
    """Exception raised when a segment is not found."""

    pass


class ReorderError(Exception):
    """Exception raised when segment reordering fails."""

    pass


class SegmentService:
    """Service for segment management operations.

    Handles segment CRUD operations, position management, and reordering.
    """

    def __init__(self, db: Session):
        """Initialize segment service.

        Args:
            db: SQLAlchemy database session
        """
        self.db = db

    def create_segment(
        self,
        room_id: int,
        title: str,
        duration_seconds: int | None = None,
        lyrics: str | None = None,
        notes: str | None = None,
    ) -> Segment:
        """Create a new segment.

        Args:
            room_id: ID of the room this segment belongs to
            title: Segment title (1-200 characters)
            duration_seconds: Duration in seconds (None for count-up)
            lyrics: Lyrics or script text (max 5000 characters)
            notes: Internal notes (max 1000 characters)

        Returns:
            Created Segment object

        Raises:
            RoomNotFoundError: If room does not exist
            ValidationError: If any field is invalid
        """
        # Verify room exists
        room = self.db.query(Room).filter(Room.id == room_id).first()
        if not room:
            raise RoomNotFoundError(f"Room with ID {room_id} not found")

        # Validate fields
        if not Segment.validate_title(title):
            raise ValidationError("Title must be between 1 and 200 characters")

        if not Segment.validate_duration(duration_seconds):
            raise ValidationError("Duration must be null or >= 0")

        if not Segment.validate_lyrics(lyrics):
            raise ValidationError("Lyrics must be <= 5000 characters")

        if not Segment.validate_notes(notes):
            raise ValidationError("Notes must be <= 1000 characters")

        # Get next position (max position + 1, or 0 if no segments)
        max_position = (
            self.db.query(Segment.position)
            .filter(Segment.room_id == room_id)
            .order_by(Segment.position.desc())
            .first()
        )
        next_position = (max_position[0] + 1) if max_position else 0

        # Create new segment
        segment = Segment(
            room_id=room_id,
            title=title.strip(),
            duration_seconds=duration_seconds,
            lyrics=lyrics,
            notes=notes,
            position=next_position,
        )

        self.db.add(segment)
        self.db.commit()
        self.db.refresh(segment)

        return segment

    def get_segment(self, segment_id: int) -> Segment:
        """Get a segment by ID.

        Args:
            segment_id: Segment ID

        Returns:
            Segment object

        Raises:
            SegmentNotFoundError: If segment does not exist
        """
        segment = self.db.query(Segment).filter(Segment.id == segment_id).first()
        if not segment:
            raise SegmentNotFoundError(f"Segment with ID {segment_id} not found")

        return segment

    def list_room_segments(self, room_id: int) -> list[Segment]:
        """List all segments in a room.

        Args:
            room_id: Room ID

        Returns:
            List of Segment objects ordered by position
        """
        segments = (
            self.db.query(Segment)
            .filter(Segment.room_id == room_id)
            .order_by(Segment.position.asc())
            .all()
        )
        return segments

    def update_segment(self, segment_id: int, **kwargs) -> Segment:
        """Update a segment.

        Args:
            segment_id: Segment ID
            **kwargs: Fields to update (title, duration_seconds, lyrics, notes)

        Returns:
            Updated Segment object

        Raises:
            SegmentNotFoundError: If segment does not exist
            ValidationError: If any field is invalid
        """
        # Get segment
        segment = self.get_segment(segment_id)

        # Validate and update fields
        if "title" in kwargs:
            title = kwargs["title"]
            if not Segment.validate_title(title):
                raise ValidationError("Title must be between 1 and 200 characters")
            segment.title = title.strip()

        if "duration_seconds" in kwargs:
            duration = kwargs["duration_seconds"]
            if not Segment.validate_duration(duration):
                raise ValidationError("Duration must be null or >= 0")
            segment.duration_seconds = duration

        if "lyrics" in kwargs:
            lyrics = kwargs["lyrics"]
            if not Segment.validate_lyrics(lyrics):
                raise ValidationError("Lyrics must be <= 5000 characters")
            segment.lyrics = lyrics

        if "notes" in kwargs:
            notes = kwargs["notes"]
            if not Segment.validate_notes(notes):
                raise ValidationError("Notes must be <= 1000 characters")
            segment.notes = notes

        self.db.commit()
        self.db.refresh(segment)

        return segment

    def delete_segment(self, segment_id: int) -> None:
        """Delete a segment and resequence positions.

        Args:
            segment_id: Segment ID

        Raises:
            SegmentNotFoundError: If segment does not exist
        """
        # Get segment
        segment = self.get_segment(segment_id)
        room_id = segment.room_id
        deleted_position = segment.position

        # Delete segment
        self.db.delete(segment)
        self.db.commit()

        # Resequence positions (decrement all positions > deleted_position)
        self.db.query(Segment).filter(
            Segment.room_id == room_id, Segment.position > deleted_position
        ).update({Segment.position: Segment.position - 1}, synchronize_session="fetch")

        self.db.commit()

    def reorder_segments(self, room_id: int, segment_ids: list[int]) -> list[Segment]:
        """Reorder segments in a room.

        Args:
            room_id: Room ID
            segment_ids: Ordered list of segment IDs

        Returns:
            List of reordered Segment objects

        Raises:
            RoomNotFoundError: If room does not exist
            ReorderError: If segment IDs are invalid or incomplete
        """
        # Verify room exists
        room = self.db.query(Room).filter(Room.id == room_id).first()
        if not room:
            raise RoomNotFoundError(f"Room with ID {room_id} not found")

        # Get all segments in room
        existing_segments = self.list_room_segments(room_id)
        existing_ids = {seg.id for seg in existing_segments}
        provided_ids = set(segment_ids)

        # Validate segment IDs
        if existing_ids != provided_ids:
            raise ReorderError(
                "Provided segment IDs do not match existing segments in room"
            )

        # Update positions
        for new_position, segment_id in enumerate(segment_ids):
            self.db.query(Segment).filter(Segment.id == segment_id).update(
                {Segment.position: new_position}, synchronize_session="fetch"
            )

        self.db.commit()

        # Return reordered segments
        return self.list_room_segments(room_id)
