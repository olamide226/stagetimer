"""Comprehensive tests for Room Pydantic schemas."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from app.schemas.room_schemas import (
    RoomCreateRequest,
    RoomListResponse,
    RoomResponse,
    RoomUpdateRequest,
)


class TestRoomCreateRequest:
    """Test suite for RoomCreateRequest schema."""

    def test_create_request_valid(self):
        """Test RoomCreateRequest with valid data.

        Verifies that a valid room name is accepted.
        """
        request = RoomCreateRequest(name="Test Room")

        assert request.name == "Test Room"

    def test_create_request_min_length(self):
        """Test RoomCreateRequest with minimum length name (1 character).

        Verifies that single character names are accepted.
        """
        request = RoomCreateRequest(name="A")

        assert request.name == "A"

    def test_create_request_max_length(self):
        """Test RoomCreateRequest with maximum length name (200 characters).

        Verifies that 200 character names are accepted.
        """
        max_name = "A" * 200
        request = RoomCreateRequest(name=max_name)

        assert request.name == max_name
        assert len(request.name) == 200

    def test_create_request_empty_name(self):
        """Test RoomCreateRequest fails with empty name.

        Verifies that empty names are rejected by Pydantic validation.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomCreateRequest(name="")

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any("at least 1 character" in str(error).lower() for error in errors)

    def test_create_request_name_too_long(self):
        """Test RoomCreateRequest fails with name exceeding 200 characters.

        Verifies that the maximum length constraint is enforced.
        """
        long_name = "A" * 201

        with pytest.raises(ValidationError) as exc_info:
            RoomCreateRequest(name=long_name)

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any("at most 200 character" in str(error).lower() for error in errors)

    def test_create_request_missing_name(self):
        """Test RoomCreateRequest fails when name field is missing.

        Verifies that the name field is required.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomCreateRequest()

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any(error["type"] == "missing" for error in errors)

    def test_create_request_special_characters(self):
        """Test RoomCreateRequest with special characters in name.

        Verifies that special characters are allowed.
        """
        special_name = "Room #1 @ Main St. (2024) - Test!"
        request = RoomCreateRequest(name=special_name)

        assert request.name == special_name

    def test_create_request_unicode_characters(self):
        """Test RoomCreateRequest with unicode characters.

        Verifies that unicode/emoji characters are supported.
        """
        unicode_name = "会议室 🎭 Salle de réunion"
        request = RoomCreateRequest(name=unicode_name)

        assert request.name == unicode_name

    def test_create_request_with_whitespace(self):
        """Test RoomCreateRequest preserves whitespace in name.

        Note: Pydantic doesn't trim whitespace automatically.
        Trimming is done at the service layer.
        """
        request = RoomCreateRequest(name="  Whitespace  ")

        assert request.name == "  Whitespace  "

    def test_create_request_json_serialization(self):
        """Test RoomCreateRequest can be serialized to JSON.

        Verifies that the schema can be converted to JSON format.
        """
        request = RoomCreateRequest(name="Test Room")
        json_data = request.model_dump()

        assert json_data == {"name": "Test Room"}


class TestRoomUpdateRequest:
    """Test suite for RoomUpdateRequest schema."""

    def test_update_request_valid(self):
        """Test RoomUpdateRequest with valid data.

        Verifies that a valid room name is accepted.
        """
        request = RoomUpdateRequest(name="Updated Room")

        assert request.name == "Updated Room"

    def test_update_request_min_length(self):
        """Test RoomUpdateRequest with minimum length name (1 character).

        Verifies that single character names are accepted.
        """
        request = RoomUpdateRequest(name="B")

        assert request.name == "B"

    def test_update_request_max_length(self):
        """Test RoomUpdateRequest with maximum length name (200 characters).

        Verifies that 200 character names are accepted.
        """
        max_name = "B" * 200
        request = RoomUpdateRequest(name=max_name)

        assert request.name == max_name
        assert len(request.name) == 200

    def test_update_request_empty_name(self):
        """Test RoomUpdateRequest fails with empty name.

        Verifies that empty names are rejected by Pydantic validation.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomUpdateRequest(name="")

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any("at least 1 character" in str(error).lower() for error in errors)

    def test_update_request_name_too_long(self):
        """Test RoomUpdateRequest fails with name exceeding 200 characters.

        Verifies that the maximum length constraint is enforced.
        """
        long_name = "B" * 201

        with pytest.raises(ValidationError) as exc_info:
            RoomUpdateRequest(name=long_name)

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any("at most 200 character" in str(error).lower() for error in errors)

    def test_update_request_missing_name(self):
        """Test RoomUpdateRequest fails when name field is missing.

        Verifies that the name field is required.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomUpdateRequest()

        errors = exc_info.value.errors()
        assert len(errors) > 0
        assert any(error["type"] == "missing" for error in errors)

    def test_update_request_json_serialization(self):
        """Test RoomUpdateRequest can be serialized to JSON.

        Verifies that the schema can be converted to JSON format.
        """
        request = RoomUpdateRequest(name="Updated Room")
        json_data = request.model_dump()

        assert json_data == {"name": "Updated Room"}


class TestRoomResponse:
    """Test suite for RoomResponse schema."""

    def test_response_valid(self):
        """Test RoomResponse with valid data.

        Verifies that a complete room response can be created.
        """
        now = datetime.now()
        response = RoomResponse(
            id=1, owner_id=100, name="Test Room", created_at=now, updated_at=now
        )

        assert response.id == 1
        assert response.owner_id == 100
        assert response.name == "Test Room"
        assert response.created_at == now
        assert response.updated_at == now

    def test_response_missing_id(self):
        """Test RoomResponse fails when id field is missing.

        Verifies that the id field is required.
        """
        now = datetime.now()

        with pytest.raises(ValidationError) as exc_info:
            RoomResponse(owner_id=100, name="Test Room", created_at=now, updated_at=now)

        errors = exc_info.value.errors()
        assert any(error["loc"][0] == "id" and error["type"] == "missing" for error in errors)

    def test_response_missing_owner_id(self):
        """Test RoomResponse fails when owner_id field is missing.

        Verifies that the owner_id field is required.
        """
        now = datetime.now()

        with pytest.raises(ValidationError) as exc_info:
            RoomResponse(id=1, name="Test Room", created_at=now, updated_at=now)

        errors = exc_info.value.errors()
        assert any(error["loc"][0] == "owner_id" and error["type"] == "missing" for error in errors)

    def test_response_missing_name(self):
        """Test RoomResponse fails when name field is missing.

        Verifies that the name field is required.
        """
        now = datetime.now()

        with pytest.raises(ValidationError) as exc_info:
            RoomResponse(id=1, owner_id=100, created_at=now, updated_at=now)

        errors = exc_info.value.errors()
        assert any(error["loc"][0] == "name" and error["type"] == "missing" for error in errors)

    def test_response_missing_created_at(self):
        """Test RoomResponse fails when created_at field is missing.

        Verifies that the created_at field is required.
        """
        now = datetime.now()

        with pytest.raises(ValidationError) as exc_info:
            RoomResponse(id=1, owner_id=100, name="Test Room", updated_at=now)

        errors = exc_info.value.errors()
        assert any(
            error["loc"][0] == "created_at" and error["type"] == "missing" for error in errors
        )

    def test_response_missing_updated_at(self):
        """Test RoomResponse fails when updated_at field is missing.

        Verifies that the updated_at field is required.
        """
        now = datetime.now()

        with pytest.raises(ValidationError) as exc_info:
            RoomResponse(id=1, owner_id=100, name="Test Room", created_at=now)

        errors = exc_info.value.errors()
        assert any(
            error["loc"][0] == "updated_at" and error["type"] == "missing" for error in errors
        )

    def test_response_json_serialization(self):
        """Test RoomResponse can be serialized to JSON.

        Verifies that the schema can be converted to JSON format.
        """
        now = datetime(2024, 1, 1, 12, 0, 0)
        response = RoomResponse(
            id=1, owner_id=100, name="Test Room", created_at=now, updated_at=now
        )

        json_data = response.model_dump()

        assert json_data["id"] == 1
        assert json_data["owner_id"] == 100
        assert json_data["name"] == "Test Room"
        assert json_data["created_at"] == now
        assert json_data["updated_at"] == now

    def test_response_from_orm_model(self):
        """Test RoomResponse can be created from ORM model.

        Verifies that the from_attributes config works correctly.
        """

        # Create a mock ORM object
        class MockRoom:
            def __init__(self):
                self.id = 1
                self.owner_id = 100
                self.name = "Test Room"
                self.created_at = datetime.now()
                self.updated_at = datetime.now()

        mock_room = MockRoom()
        response = RoomResponse.model_validate(mock_room)

        assert response.id == mock_room.id
        assert response.owner_id == mock_room.owner_id
        assert response.name == mock_room.name
        assert response.created_at == mock_room.created_at
        assert response.updated_at == mock_room.updated_at


class TestRoomListResponse:
    """Test suite for RoomListResponse schema."""

    def test_list_response_valid(self):
        """Test RoomListResponse with valid data.

        Verifies that a room list response can be created.
        """
        now = datetime.now()
        room1 = RoomResponse(id=1, owner_id=100, name="Room 1", created_at=now, updated_at=now)
        room2 = RoomResponse(id=2, owner_id=100, name="Room 2", created_at=now, updated_at=now)

        response = RoomListResponse(rooms=[room1, room2], total=2)

        assert len(response.rooms) == 2
        assert response.total == 2
        assert response.rooms[0].id == 1
        assert response.rooms[1].id == 2

    def test_list_response_empty(self):
        """Test RoomListResponse with empty list.

        Verifies that an empty room list is valid.
        """
        response = RoomListResponse(rooms=[], total=0)

        assert response.rooms == []
        assert response.total == 0

    def test_list_response_missing_rooms(self):
        """Test RoomListResponse fails when rooms field is missing.

        Verifies that the rooms field is required.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomListResponse(total=0)

        errors = exc_info.value.errors()
        assert any(error["loc"][0] == "rooms" and error["type"] == "missing" for error in errors)

    def test_list_response_missing_total(self):
        """Test RoomListResponse fails when total field is missing.

        Verifies that the total field is required.
        """
        with pytest.raises(ValidationError) as exc_info:
            RoomListResponse(rooms=[])

        errors = exc_info.value.errors()
        assert any(error["loc"][0] == "total" and error["type"] == "missing" for error in errors)

    def test_list_response_total_mismatch(self):
        """Test RoomListResponse allows total to not match rooms length.

        Note: The schema doesn't enforce that total matches len(rooms).
        This documents current behavior.
        """
        now = datetime.now()
        room = RoomResponse(id=1, owner_id=100, name="Room 1", created_at=now, updated_at=now)

        # This is allowed by the schema
        response = RoomListResponse(rooms=[room], total=5)

        assert len(response.rooms) == 1
        assert response.total == 5

    def test_list_response_json_serialization(self):
        """Test RoomListResponse can be serialized to JSON.

        Verifies that the schema can be converted to JSON format.
        """
        now = datetime(2024, 1, 1, 12, 0, 0)
        room = RoomResponse(id=1, owner_id=100, name="Room 1", created_at=now, updated_at=now)

        response = RoomListResponse(rooms=[room], total=1)
        json_data = response.model_dump()

        assert "rooms" in json_data
        assert "total" in json_data
        assert len(json_data["rooms"]) == 1
        assert json_data["total"] == 1
        assert json_data["rooms"][0]["id"] == 1
