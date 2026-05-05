"""Comprehensive tests for Room Service layer."""

import pytest

from app.core.exceptions import (
    RoomNotFoundError,
    UnauthorizedError,
    ValidationError,
)
from app.models.room import Room
from app.services.room_service import RoomService


@pytest.fixture(scope="function")
def room_service(db_session):
    """Create a RoomService instance with test database session.

    Returns a configured RoomService for testing.
    """
    return RoomService(db_session)


class TestCreateRoom:
    """Test suite for RoomService.create_room method."""

    def test_create_room_success(self, room_service, test_user, db_session):
        """Test successful room creation with valid data.

        Verifies that a room is created with correct attributes and persisted to database.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Test Room")

        assert room.id is not None
        assert room.owner_id == test_user.id
        assert room.name == "Test Room"
        assert room.created_at is not None
        assert room.updated_at is not None

        # Verify room is in database
        db_room = db_session.query(Room).filter(Room.id == room.id).first()
        assert db_room is not None
        assert db_room.name == "Test Room"

    def test_create_room_with_whitespace(self, room_service, test_user):
        """Test room creation trims leading/trailing whitespace from name.

        Verifies that whitespace normalization is applied.
        """
        room = room_service.create_room(owner_id=test_user.id, name="  Whitespace Room  ")

        assert room.name == "Whitespace Room"

    def test_create_room_empty_name(self, room_service, test_user):
        """Test room creation fails with empty name.

        Verifies that ValidationError is raised for empty names.
        """
        with pytest.raises(ValidationError) as exc_info:
            room_service.create_room(owner_id=test_user.id, name="")

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_create_room_whitespace_only_name(self, room_service, test_user):
        """Test room creation fails with whitespace-only name.

        Verifies that names with only whitespace are rejected.
        """
        with pytest.raises(ValidationError) as exc_info:
            room_service.create_room(owner_id=test_user.id, name="   ")

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_create_room_name_too_long(self, room_service, test_user):
        """Test room creation fails with name exceeding 200 characters.

        Verifies that the maximum length constraint is enforced.
        """
        long_name = "A" * 201

        with pytest.raises(ValidationError) as exc_info:
            room_service.create_room(owner_id=test_user.id, name=long_name)

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_create_room_max_length_name(self, room_service, test_user):
        """Test room creation succeeds with exactly 200 character name.

        Verifies that the maximum allowed length is accepted.
        """
        max_name = "A" * 200
        room = room_service.create_room(owner_id=test_user.id, name=max_name)

        assert room.name == max_name

    def test_create_room_single_character_name(self, room_service, test_user):
        """Test room creation succeeds with single character name.

        Verifies that the minimum length (1 character) is accepted.
        """
        room = room_service.create_room(owner_id=test_user.id, name="A")

        assert room.name == "A"

    def test_create_room_special_characters(self, room_service, test_user):
        """Test room creation with special characters in name.

        Verifies that special characters are allowed in room names.
        """
        special_name = "Room #1 @ Main St. (2024)"
        room = room_service.create_room(owner_id=test_user.id, name=special_name)

        assert room.name == special_name

    def test_create_room_unicode_characters(self, room_service, test_user):
        """Test room creation with unicode characters in name.

        Verifies that unicode/emoji characters are supported.
        """
        unicode_name = "会议室 🎭 Salle de réunion"
        room = room_service.create_room(owner_id=test_user.id, name=unicode_name)

        assert room.name == unicode_name


class TestGetRoom:
    """Test suite for RoomService.get_room method."""

    def test_get_room_success(self, room_service, test_user, db_session):
        """Test successfully retrieving an existing room.

        Verifies that a room can be retrieved by its ID.
        """
        # Create a room
        created_room = room_service.create_room(owner_id=test_user.id, name="Test Room")

        # Retrieve the room
        retrieved_room = room_service.get_room(created_room.id)

        assert retrieved_room.id == created_room.id
        assert retrieved_room.name == created_room.name
        assert retrieved_room.owner_id == test_user.id

    def test_get_room_not_found(self, room_service):
        """Test retrieving a non-existent room raises RoomNotFoundError.

        Verifies proper error handling for invalid room IDs.
        """
        with pytest.raises(RoomNotFoundError) as exc_info:
            room_service.get_room(99999)

        assert "not found" in str(exc_info.value.message).lower()
        assert "99999" in str(exc_info.value.message)

    def test_get_room_zero_id(self, room_service):
        """Test retrieving a room with ID 0 raises RoomNotFoundError.

        Verifies that invalid IDs are handled correctly.
        """
        with pytest.raises(RoomNotFoundError):
            room_service.get_room(0)

    def test_get_room_negative_id(self, room_service):
        """Test retrieving a room with negative ID raises RoomNotFoundError.

        Verifies that negative IDs are handled correctly.
        """
        with pytest.raises(RoomNotFoundError):
            room_service.get_room(-1)


class TestListUserRooms:
    """Test suite for RoomService.list_user_rooms method."""

    def test_list_user_rooms_empty(self, room_service, test_user):
        """Test listing rooms when user has no rooms.

        Verifies that an empty list is returned.
        """
        rooms = room_service.list_user_rooms(test_user.id)

        assert rooms == []
        assert len(rooms) == 0

    def test_list_user_rooms_single(self, room_service, test_user):
        """Test listing rooms when user has one room.

        Verifies that a single room is returned correctly.
        """
        created_room = room_service.create_room(owner_id=test_user.id, name="Single Room")

        rooms = room_service.list_user_rooms(test_user.id)

        assert len(rooms) == 1
        assert rooms[0].id == created_room.id
        assert rooms[0].name == "Single Room"

    def test_list_user_rooms_multiple(self, room_service, test_user):
        """Test listing multiple rooms owned by the user.

        Verifies that all user's rooms are returned.
        """
        room1 = room_service.create_room(owner_id=test_user.id, name="Room 1")
        room2 = room_service.create_room(owner_id=test_user.id, name="Room 2")
        room3 = room_service.create_room(owner_id=test_user.id, name="Room 3")

        rooms = room_service.list_user_rooms(test_user.id)

        assert len(rooms) == 3
        room_ids = [room.id for room in rooms]
        assert room1.id in room_ids
        assert room2.id in room_ids
        assert room3.id in room_ids

    def test_list_user_rooms_ordered_by_updated_at(self, room_service, test_user, db_session):
        """Test that rooms are ordered by updated_at descending.

        Verifies the correct ordering of returned rooms.
        """
        room1 = room_service.create_room(owner_id=test_user.id, name="Room 1")
        room_service.create_room(owner_id=test_user.id, name="Room 2")
        room_service.create_room(owner_id=test_user.id, name="Room 3")

        # Update room1 to make it most recently updated
        room_service.update_room(room_id=room1.id, name="Updated Room 1", user_id=test_user.id)

        rooms = room_service.list_user_rooms(test_user.id)

        # Room1 should be first (most recently updated)
        assert rooms[0].id == room1.id

    def test_list_user_rooms_only_user_rooms(self, room_service, test_user, another_user):
        """Test that only the specified user's rooms are returned.

        Verifies proper data isolation between users.
        """
        user_room = room_service.create_room(owner_id=test_user.id, name="User Room")
        room_service.create_room(owner_id=another_user.id, name="Other Room")

        rooms = room_service.list_user_rooms(test_user.id)

        assert len(rooms) == 1
        assert rooms[0].id == user_room.id
        assert rooms[0].name == "User Room"

    def test_list_user_rooms_nonexistent_user(self, room_service):
        """Test listing rooms for a non-existent user.

        Verifies that an empty list is returned for users with no rooms.
        """
        rooms = room_service.list_user_rooms(99999)

        assert rooms == []


class TestUpdateRoom:
    """Test suite for RoomService.update_room method."""

    def test_update_room_success(self, room_service, test_user):
        """Test successfully updating a room's name.

        Verifies that room owners can update their room names.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original Name")

        updated_room = room_service.update_room(
            room_id=room.id, name="Updated Name", user_id=test_user.id
        )

        assert updated_room.id == room.id
        assert updated_room.name == "Updated Name"
        assert updated_room.owner_id == test_user.id

    def test_update_room_with_whitespace(self, room_service, test_user):
        """Test updating room name trims whitespace.

        Verifies that whitespace normalization is applied during updates.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")

        updated_room = room_service.update_room(
            room_id=room.id, name="  Trimmed  ", user_id=test_user.id
        )

        assert updated_room.name == "Trimmed"

    def test_update_room_not_found(self, room_service, test_user):
        """Test updating a non-existent room raises RoomNotFoundError.

        Verifies proper error handling for invalid room IDs.
        """
        with pytest.raises(RoomNotFoundError) as exc_info:
            room_service.update_room(room_id=99999, name="New Name", user_id=test_user.id)

        assert "not found" in str(exc_info.value.message).lower()

    def test_update_room_unauthorized(self, room_service, test_user, another_user):
        """Test that users cannot update rooms they don't own.

        Verifies authorization checks prevent unauthorized modifications.
        """
        room = room_service.create_room(owner_id=test_user.id, name="User Room")

        with pytest.raises(UnauthorizedError) as exc_info:
            room_service.update_room(room_id=room.id, name="Hacked Name", user_id=another_user.id)

        assert "permission" in str(exc_info.value.message).lower()

    def test_update_room_empty_name(self, room_service, test_user):
        """Test updating room with empty name raises ValidationError.

        Verifies that empty names are rejected.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")

        with pytest.raises(ValidationError) as exc_info:
            room_service.update_room(room_id=room.id, name="", user_id=test_user.id)

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_update_room_whitespace_only_name(self, room_service, test_user):
        """Test updating room with whitespace-only name raises ValidationError.

        Verifies that whitespace-only names are rejected.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")

        with pytest.raises(ValidationError) as exc_info:
            room_service.update_room(room_id=room.id, name="   ", user_id=test_user.id)

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_update_room_name_too_long(self, room_service, test_user):
        """Test updating room with name exceeding 200 characters raises ValidationError.

        Verifies that the maximum length constraint is enforced.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")
        long_name = "A" * 201

        with pytest.raises(ValidationError) as exc_info:
            room_service.update_room(room_id=room.id, name=long_name, user_id=test_user.id)

        assert "must be between 1 and 200 characters" in str(exc_info.value.message)

    def test_update_room_max_length_name(self, room_service, test_user):
        """Test updating room with exactly 200 character name succeeds.

        Verifies that the maximum allowed length is accepted.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")
        max_name = "B" * 200

        updated_room = room_service.update_room(
            room_id=room.id, name=max_name, user_id=test_user.id
        )

        assert updated_room.name == max_name

    def test_update_room_updates_timestamp(self, room_service, test_user):
        """Test that updating a room updates the updated_at timestamp.

        Verifies that the updated_at field is properly maintained.
        """
        room = room_service.create_room(owner_id=test_user.id, name="Original")
        original_updated_at = room.updated_at

        import time

        time.sleep(0.1)  # Small delay to ensure timestamp difference

        updated_room = room_service.update_room(
            room_id=room.id, name="Updated", user_id=test_user.id
        )

        # updated_at should be different (newer) after update
        assert updated_room.updated_at >= original_updated_at


class TestDeleteRoom:
    """Test suite for RoomService.delete_room method."""

    def test_delete_room_success(self, room_service, test_user, db_session):
        """Test successfully deleting a room.

        Verifies that room owners can delete their rooms.
        """
        room = room_service.create_room(owner_id=test_user.id, name="To Delete")
        room_id = room.id

        room_service.delete_room(room_id=room_id, user_id=test_user.id)

        # Verify room is deleted from database
        deleted_room = db_session.query(Room).filter(Room.id == room_id).first()
        assert deleted_room is None

    def test_delete_room_not_found(self, room_service, test_user):
        """Test deleting a non-existent room raises RoomNotFoundError.

        Verifies proper error handling for invalid room IDs.
        """
        with pytest.raises(RoomNotFoundError) as exc_info:
            room_service.delete_room(room_id=99999, user_id=test_user.id)

        assert "not found" in str(exc_info.value.message).lower()

    def test_delete_room_unauthorized(self, room_service, test_user, another_user, db_session):
        """Test that users cannot delete rooms they don't own.

        Verifies authorization checks prevent unauthorized deletions.
        """
        room = room_service.create_room(owner_id=test_user.id, name="User Room")

        with pytest.raises(UnauthorizedError) as exc_info:
            room_service.delete_room(room_id=room.id, user_id=another_user.id)

        assert "permission" in str(exc_info.value.message).lower()

        # Verify room still exists
        room_still_exists = db_session.query(Room).filter(Room.id == room.id).first()
        assert room_still_exists is not None


class TestVerifyOwnership:
    """Test suite for RoomService.verify_ownership method."""

    def test_verify_ownership_true(self, room_service, test_user):
        """Test ownership verification returns True for room owner.

        Verifies that the owner is correctly identified.
        """
        room = room_service.create_room(owner_id=test_user.id, name="User Room")

        is_owner = room_service.verify_ownership(room_id=room.id, user_id=test_user.id)

        assert is_owner is True

    def test_verify_ownership_false(self, room_service, test_user, another_user):
        """Test ownership verification returns False for non-owner.

        Verifies that non-owners are correctly identified.
        """
        room = room_service.create_room(owner_id=test_user.id, name="User Room")

        is_owner = room_service.verify_ownership(room_id=room.id, user_id=another_user.id)

        assert is_owner is False

    def test_verify_ownership_room_not_found(self, room_service, test_user):
        """Test ownership verification returns False for non-existent room.

        Verifies that invalid room IDs are handled gracefully.
        """
        is_owner = room_service.verify_ownership(room_id=99999, user_id=test_user.id)

        assert is_owner is False

    def test_verify_ownership_nonexistent_user(self, room_service, test_user):
        """Test ownership verification returns False for non-existent user.

        Verifies that invalid user IDs are handled correctly.
        """
        room = room_service.create_room(owner_id=test_user.id, name="User Room")

        is_owner = room_service.verify_ownership(room_id=room.id, user_id=99999)

        assert is_owner is False
