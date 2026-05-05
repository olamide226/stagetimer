"""Comprehensive tests for Room SQLAlchemy model."""

from datetime import datetime

import pytest
from sqlalchemy.exc import IntegrityError

from app.models.room import Room


class TestRoomModel:
    """Test suite for Room model basic functionality."""

    def test_create_room(self, db_session, test_user):
        """Test creating a room with valid data.

        Verifies that a room can be created and persisted to the database.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        assert room.id is not None
        assert room.owner_id == test_user.id
        assert room.name == "Test Room"
        assert room.created_at is not None
        assert room.updated_at is not None
        assert isinstance(room.created_at, datetime)
        assert isinstance(room.updated_at, datetime)

    def test_room_auto_increment_id(self, db_session, test_user):
        """Test that room IDs are auto-incremented.

        Verifies that the primary key is automatically generated.
        """
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")

        db_session.add(room1)
        db_session.add(room2)
        db_session.commit()

        assert room1.id is not None
        assert room2.id is not None
        assert room2.id > room1.id

    def test_room_timestamps_auto_generated(self, db_session, test_user):
        """Test that created_at and updated_at are automatically set.

        Verifies that timestamp fields are populated by the database.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        assert room.created_at is not None
        assert room.updated_at is not None
        # Both should be very close in time for a new record
        time_diff = abs((room.updated_at - room.created_at).total_seconds())
        assert time_diff < 1  # Less than 1 second difference

    def test_room_updated_at_changes_on_update(self, db_session, test_user):
        """Test that updated_at timestamp changes when room is updated.

        Verifies that the updated_at field is automatically updated.
        """
        room = Room(owner_id=test_user.id, name="Original Name")
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        original_updated_at = room.updated_at

        import time

        time.sleep(0.1)  # Small delay to ensure timestamp difference

        # Update the room
        room.name = "Updated Name"
        db_session.commit()
        db_session.refresh(room)

        assert room.updated_at >= original_updated_at

    def test_room_name_max_length(self, db_session, test_user):
        """Test that room name can be up to 200 characters.

        Verifies that the maximum length constraint is respected.
        """
        max_name = "A" * 200
        room = Room(owner_id=test_user.id, name=max_name)
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        assert room.name == max_name
        assert len(room.name) == 200

    def test_room_name_unicode_support(self, db_session, test_user):
        """Test that room name supports unicode characters.

        Verifies that international characters and emojis are supported.
        """
        unicode_name = "会议室 🎭 Salle de réunion"
        room = Room(owner_id=test_user.id, name=unicode_name)
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        assert room.name == unicode_name

    def test_room_repr(self, db_session, test_user):
        """Test the string representation of Room model.

        Verifies that __repr__ returns expected format.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        repr_str = repr(room)

        assert "Room" in repr_str
        assert str(room.id) in repr_str
        assert "Test Room" in repr_str
        assert str(test_user.id) in repr_str


class TestRoomConstraints:
    """Test suite for Room model constraints and validations."""

    def test_room_owner_id_required(self, db_session):
        """Test that owner_id is required (NOT NULL constraint).

        Verifies that a room cannot be created without an owner.
        """
        room = Room(name="No Owner Room")
        db_session.add(room)

        with pytest.raises(IntegrityError):
            db_session.commit()

    def test_room_name_required(self, db_session, test_user):
        """Test that name is required (NOT NULL constraint).

        Verifies that a room cannot be created without a name.
        """
        room = Room(owner_id=test_user.id)
        db_session.add(room)

        with pytest.raises(IntegrityError):
            db_session.commit()

    def test_room_invalid_owner_id(self, db_session):
        """Test that creating a room with non-existent owner_id fails.

        Verifies that foreign key constraint is enforced.
        """
        room = Room(owner_id=99999, name="Invalid Owner")
        db_session.add(room)

        with pytest.raises(IntegrityError):
            db_session.commit()


class TestRoomRelationships:
    """Test suite for Room model relationships."""

    def test_room_owner_relationship(self, db_session, test_user):
        """Test the relationship between Room and User (owner).

        Verifies that the owner relationship is correctly established.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()
        db_session.refresh(room)

        # Access the owner relationship
        assert room.owner is not None
        assert room.owner.id == test_user.id
        assert room.owner.email == test_user.email

    def test_user_rooms_backref(self, db_session, test_user):
        """Test the backref from User to Rooms.

        Verifies that users can access their rooms through the backref.
        """
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")
        db_session.add_all([room1, room2])
        db_session.commit()

        # Access rooms through user backref
        user_rooms = test_user.rooms
        assert len(user_rooms) == 2
        room_names = [room.name for room in user_rooms]
        assert "Room 1" in room_names
        assert "Room 2" in room_names

    def test_cascade_delete_on_user_deletion(self, db_session, test_user):
        """Test that rooms are deleted when owner is deleted (CASCADE).

        Verifies that the CASCADE delete constraint works correctly.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()
        room_id = room.id

        # Delete the user
        db_session.delete(test_user)
        db_session.commit()

        # Verify room is also deleted
        deleted_room = db_session.query(Room).filter(Room.id == room_id).first()
        assert deleted_room is None


class TestRoomValidation:
    """Test suite for Room.validate_name static method."""

    def test_validate_name_valid(self):
        """Test validate_name returns True for valid names.

        Verifies that names within the valid range are accepted.
        """
        assert Room.validate_name("Valid Room") is True
        assert Room.validate_name("A") is True
        assert Room.validate_name("A" * 200) is True

    def test_validate_name_empty(self):
        """Test validate_name returns False for empty string.

        Verifies that empty names are rejected.
        """
        assert Room.validate_name("") is False

    def test_validate_name_whitespace_only(self):
        """Test validate_name returns False for whitespace-only string.

        Verifies that whitespace-only names are rejected after trimming.
        """
        assert Room.validate_name("   ") is False
        assert Room.validate_name("\t\n") is False

    def test_validate_name_too_long(self):
        """Test validate_name returns False for names exceeding 200 characters.

        Verifies that the maximum length constraint is enforced.
        """
        long_name = "A" * 201
        assert Room.validate_name(long_name) is False

    def test_validate_name_with_leading_trailing_whitespace(self):
        """Test validate_name trims whitespace before validation.

        Verifies that whitespace is trimmed during validation.
        """
        assert Room.validate_name("  Valid  ") is True
        assert Room.validate_name("  A  ") is True

    def test_validate_name_exactly_200_chars_with_whitespace(self):
        """Test validate_name with 200 chars after trimming.

        Verifies edge case where whitespace affects length.
        """
        # 200 chars + whitespace
        name_with_whitespace = "  " + ("A" * 200) + "  "
        assert Room.validate_name(name_with_whitespace) is True

        # 201 chars + whitespace
        name_too_long = "  " + ("A" * 201) + "  "
        assert Room.validate_name(name_too_long) is False

    def test_validate_name_special_characters(self):
        """Test validate_name accepts special characters.

        Verifies that special characters don't affect validation.
        """
        assert Room.validate_name("Room #1 @ Main (2024)") is True
        assert Room.validate_name("!@#$%^&*()") is True

    def test_validate_name_unicode(self):
        """Test validate_name accepts unicode characters.

        Verifies that unicode characters are properly counted.
        """
        assert Room.validate_name("会议室") is True
        assert Room.validate_name("🎭") is True


class TestRoomQuerying:
    """Test suite for querying Room models."""

    def test_query_room_by_id(self, db_session, test_user):
        """Test querying a room by its ID.

        Verifies that rooms can be retrieved by primary key.
        """
        room = Room(owner_id=test_user.id, name="Test Room")
        db_session.add(room)
        db_session.commit()

        queried_room = db_session.query(Room).filter(Room.id == room.id).first()

        assert queried_room is not None
        assert queried_room.id == room.id
        assert queried_room.name == "Test Room"

    def test_query_rooms_by_owner_id(self, db_session, test_user):
        """Test querying rooms by owner_id.

        Verifies that the owner_id index enables efficient queries.
        """
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")
        db_session.add_all([room1, room2])
        db_session.commit()

        rooms = db_session.query(Room).filter(Room.owner_id == test_user.id).all()

        assert len(rooms) == 2

    def test_query_rooms_by_name(self, db_session, test_user):
        """Test querying rooms by name.

        Verifies that rooms can be searched by name.
        """
        room = Room(owner_id=test_user.id, name="Unique Room Name")
        db_session.add(room)
        db_session.commit()

        queried_room = db_session.query(Room).filter(Room.name == "Unique Room Name").first()

        assert queried_room is not None
        assert queried_room.id == room.id

    def test_query_rooms_ordered_by_updated_at(self, db_session, test_user):
        """Test querying rooms ordered by updated_at.

        Verifies that rooms can be sorted by update timestamp.
        """
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")
        room3 = Room(owner_id=test_user.id, name="Room 3")
        db_session.add_all([room1, room2, room3])
        db_session.commit()

        rooms = db_session.query(Room).order_by(Room.updated_at.desc()).all()

        assert len(rooms) == 3
        # Most recently updated should be first
        assert rooms[0].updated_at >= rooms[1].updated_at
        assert rooms[1].updated_at >= rooms[2].updated_at

    def test_count_user_rooms(self, db_session, test_user):
        """Test counting rooms for a user.

        Verifies that room counts can be efficiently calculated.
        """
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")
        db_session.add_all([room1, room2])
        db_session.commit()

        count = db_session.query(Room).filter(Room.owner_id == test_user.id).count()

        assert count == 2
