"""Room service for CRUD operations and ownership management."""

from sqlalchemy.orm import Session

from app.core.exceptions import (
    RoomNotFoundError,
    UnauthorizedError,
    ValidationError,
)
from app.models.room import Room


class RoomService:
    """Service for room management operations.

    Handles room CRUD operations and ownership verification.
    """

    def __init__(self, db: Session):
        """Initialize room service.

        Args:
            db: SQLAlchemy database session
        """
        self.db = db

    def create_room(self, owner_id: int, name: str) -> Room:
        """Create a new room.

        Args:
            owner_id: ID of the user who owns the room
            name: Room name (1-200 characters)

        Returns:
            Created Room object

        Raises:
            ValidationError: If name is invalid
        """
        # Validate room name
        if not Room.validate_name(name):
            raise ValidationError("Room name must be between 1 and 200 characters")

        # Create new room
        room = Room(owner_id=owner_id, name=name.strip())

        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)

        return room

    def get_room(self, room_id: int) -> Room:
        """Get a room by ID.

        Args:
            room_id: Room ID

        Returns:
            Room object

        Raises:
            RoomNotFoundError: If room does not exist
        """
        room = self.db.query(Room).filter(Room.id == room_id).first()
        if not room:
            raise RoomNotFoundError(f"Room with ID {room_id} not found")

        return room

    def list_user_rooms(self, user_id: int) -> list[Room]:
        """List all rooms owned by a user.

        Args:
            user_id: User ID

        Returns:
            List of Room objects ordered by updated_at descending
        """
        rooms = (
            self.db.query(Room)
            .filter(Room.owner_id == user_id)
            .order_by(Room.updated_at.desc())
            .all()
        )
        return rooms

    def update_room(self, room_id: int, name: str, user_id: int) -> Room:
        """Update a room's name.

        Args:
            room_id: Room ID
            name: New room name (1-200 characters)
            user_id: ID of user attempting the update

        Returns:
            Updated Room object

        Raises:
            RoomNotFoundError: If room does not exist
            UnauthorizedError: If user is not the room owner
            ValidationError: If name is invalid
        """
        # Get room
        room = self.get_room(room_id)

        # Verify ownership
        if not self.verify_ownership(room_id, user_id):
            raise UnauthorizedError("You do not have permission to update this room")

        # Validate new name
        if not Room.validate_name(name):
            raise ValidationError("Room name must be between 1 and 200 characters")

        # Update room
        room.name = name.strip()
        self.db.commit()
        self.db.refresh(room)

        return room

    def delete_room(self, room_id: int, user_id: int) -> None:
        """Delete a room.

        Args:
            room_id: Room ID
            user_id: ID of user attempting the deletion

        Raises:
            RoomNotFoundError: If room does not exist
            UnauthorizedError: If user is not the room owner
        """
        # Get room
        room = self.get_room(room_id)

        # Verify ownership
        if not self.verify_ownership(room_id, user_id):
            raise UnauthorizedError("You do not have permission to delete this room")

        # Delete room
        self.db.delete(room)
        self.db.commit()

    def verify_ownership(self, room_id: int, user_id: int) -> bool:
        """Verify if a user owns a room.

        Args:
            room_id: Room ID
            user_id: User ID

        Returns:
            True if user owns the room, False otherwise
        """
        room = self.db.query(Room).filter(Room.id == room_id).first()
        if not room:
            return False

        return room.owner_id == user_id
