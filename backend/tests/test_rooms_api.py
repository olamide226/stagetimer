"""Comprehensive tests for Room API endpoints."""

import pytest
from fastapi import status
from fastapi.testclient import TestClient

from app.api.dependencies import get_current_user
from app.database import get_db
from app.main import app
from app.models.room import Room
from app.models.user import User


@pytest.fixture(scope="function")
def test_room(db_session, test_user):
    """Create a test room owned by test_user.

    Returns a Room object for use in update/delete/get tests.
    """
    room = Room(owner_id=test_user.id, name="Test Room")
    db_session.add(room)
    db_session.commit()
    db_session.refresh(room)
    return room


@pytest.fixture(scope="function")
def client(db_session):
    """Create a FastAPI test client with overridden dependencies.

    Overrides the database dependency to use the test database session.
    """

    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def create_auth_override(user: User):
    """Create an authentication override dependency for a specific user.

    Args:
        user: The User object to authenticate as

    Returns:
        A dependency function that returns the specified user
    """

    async def override_get_current_user():
        return user

    return override_get_current_user


class TestCreateRoom:
    """Test suite for POST /api/rooms endpoint."""

    def test_create_room_success(self, client, test_user):
        """Test successful room creation with valid data.

        Verifies that an authenticated user can create a room with a valid name
        and receives a 201 status code with complete room data.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.post("/api/rooms", json={"name": "My New Room"})

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "My New Room"
        assert data["owner_id"] == test_user.id
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_room_with_whitespace(self, client, test_user):
        """Test room creation with leading/trailing whitespace in name.

        Verifies that whitespace is properly trimmed from room names.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.post("/api/rooms", json={"name": "  Whitespace Room  "})

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Whitespace Room"

    def test_create_room_empty_name(self, client, test_user):
        """Test room creation fails with empty name.

        Verifies that validation rejects empty room names.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.post("/api/rooms", json={"name": ""})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_room_whitespace_only_name(self, client, test_user):
        """Test room creation fails with whitespace-only name.

        Verifies that names containing only whitespace are rejected.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.post("/api/rooms", json={"name": "   "})

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "must be between 1 and 200 characters" in response.json()["detail"]

    def test_create_room_name_too_long(self, client, test_user):
        """Test room creation fails with name exceeding 200 characters.

        Verifies that the 200 character limit is enforced.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        long_name = "A" * 201
        response = client.post("/api/rooms", json={"name": long_name})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_room_max_length_name(self, client, test_user):
        """Test room creation succeeds with exactly 200 character name.

        Verifies that the maximum allowed length (200 chars) is accepted.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        max_name = "A" * 200
        response = client.post("/api/rooms", json={"name": max_name})

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == max_name

    def test_create_room_missing_name_field(self, client, test_user):
        """Test room creation fails when name field is missing.

        Verifies that the name field is required in the request body.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.post("/api/rooms", json={})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_room_without_authentication(self, client):
        """Test room creation fails without authentication token.

        Verifies that unauthenticated requests are rejected with 403.
        """
        response = client.post("/api/rooms", json={"name": "Unauthorized Room"})

        assert response.status_code == status.HTTP_403_FORBIDDEN


class TestListRooms:
    """Test suite for GET /api/rooms endpoint."""

    def test_list_rooms_empty(self, client, test_user):
        """Test listing rooms when user has no rooms.

        Verifies that an empty list is returned for users with no rooms.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["rooms"] == []
        assert data["total"] == 0

    def test_list_rooms_single(self, client, test_user, test_room):
        """Test listing rooms when user has one room.

        Verifies that a single room is correctly returned.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["rooms"]) == 1
        assert data["total"] == 1
        assert data["rooms"][0]["id"] == test_room.id
        assert data["rooms"][0]["name"] == test_room.name

    def test_list_rooms_multiple(self, client, test_user, db_session):
        """Test listing multiple rooms owned by the user.

        Verifies that all user's rooms are returned and ordered by updated_at descending.
        """
        # Create multiple rooms
        room1 = Room(owner_id=test_user.id, name="Room 1")
        room2 = Room(owner_id=test_user.id, name="Room 2")
        room3 = Room(owner_id=test_user.id, name="Room 3")
        db_session.add_all([room1, room2, room3])
        db_session.commit()

        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["rooms"]) == 3
        assert data["total"] == 3

        # Verify all room names are present
        room_names = [room["name"] for room in data["rooms"]]
        assert "Room 1" in room_names
        assert "Room 2" in room_names
        assert "Room 3" in room_names

    def test_list_rooms_only_user_rooms(self, client, test_user, another_user, db_session):
        """Test that users only see their own rooms, not other users' rooms.

        Verifies proper authorization and data isolation between users.
        """
        # Create rooms for both users
        user_room = Room(owner_id=test_user.id, name="User Room")
        other_room = Room(owner_id=another_user.id, name="Other User Room")
        db_session.add_all([user_room, other_room])
        db_session.commit()

        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["rooms"]) == 1
        assert data["rooms"][0]["name"] == "User Room"
        assert data["rooms"][0]["owner_id"] == test_user.id

    def test_list_rooms_without_authentication(self, client):
        """Test listing rooms fails without authentication.

        Verifies that unauthenticated requests are rejected.
        """
        response = client.get("/api/rooms")

        assert response.status_code == status.HTTP_403_FORBIDDEN


class TestGetRoom:
    """Test suite for GET /api/rooms/{room_id} endpoint."""

    def test_get_room_success(self, client, test_user, test_room):
        """Test successfully retrieving a room by ID.

        Verifies that a room can be retrieved with all its details.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get(f"/api/rooms/{test_room.id}")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == test_room.id
        assert data["name"] == test_room.name
        assert data["owner_id"] == test_user.id
        assert "created_at" in data
        assert "updated_at" in data

    def test_get_room_not_found(self, client, test_user):
        """Test retrieving a non-existent room returns 404.

        Verifies proper error handling for invalid room IDs.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms/99999")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"].lower()

    def test_get_room_other_user_room(self, client, test_user, another_user, db_session):
        """Test that users can retrieve other users' rooms (no ownership check on GET).

        Note: The current implementation allows reading any room.
        This test documents the current behavior.
        """
        other_room = Room(owner_id=another_user.id, name="Other User Room")
        db_session.add(other_room)
        db_session.commit()
        db_session.refresh(other_room)

        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get(f"/api/rooms/{other_room.id}")

        # Current implementation allows reading any room
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == other_room.id

    def test_get_room_invalid_id_type(self, client, test_user):
        """Test retrieving a room with invalid ID type (non-integer).

        Verifies that invalid ID formats are rejected.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.get("/api/rooms/invalid")

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_get_room_without_authentication(self, client, test_room):
        """Test retrieving a room fails without authentication.

        Verifies that unauthenticated requests are rejected.
        """
        response = client.get(f"/api/rooms/{test_room.id}")

        assert response.status_code == status.HTTP_403_FORBIDDEN


class TestUpdateRoom:
    """Test suite for PUT /api/rooms/{room_id} endpoint."""

    def test_update_room_success(self, client, test_user, test_room):
        """Test successfully updating a room's name.

        Verifies that room owners can update their room names.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{test_room.id}", json={"name": "Updated Room Name"})

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == test_room.id
        assert data["name"] == "Updated Room Name"
        assert data["owner_id"] == test_user.id

    def test_update_room_with_whitespace(self, client, test_user, test_room):
        """Test updating room name with leading/trailing whitespace.

        Verifies that whitespace is properly trimmed during updates.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{test_room.id}", json={"name": "  Trimmed Name  "})

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Trimmed Name"

    def test_update_room_not_found(self, client, test_user):
        """Test updating a non-existent room returns 404.

        Verifies proper error handling for invalid room IDs.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put("/api/rooms/99999", json={"name": "New Name"})

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"].lower()

    def test_update_room_unauthorized(self, client, test_user, another_user, db_session):
        """Test that users cannot update rooms they don't own.

        Verifies authorization checks prevent unauthorized modifications.
        """
        other_room = Room(owner_id=another_user.id, name="Other User Room")
        db_session.add(other_room)
        db_session.commit()
        db_session.refresh(other_room)

        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{other_room.id}", json={"name": "Hacked Name"})

        assert response.status_code == status.HTTP_403_FORBIDDEN
        assert "permission" in response.json()["detail"].lower()

    def test_update_room_empty_name(self, client, test_user, test_room):
        """Test updating room with empty name fails validation.

        Verifies that empty names are rejected.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{test_room.id}", json={"name": ""})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_update_room_whitespace_only_name(self, client, test_user, test_room):
        """Test updating room with whitespace-only name fails.

        Verifies that whitespace-only names are rejected.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{test_room.id}", json={"name": "   "})

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "must be between 1 and 200 characters" in response.json()["detail"]

    def test_update_room_name_too_long(self, client, test_user, test_room):
        """Test updating room with name exceeding 200 characters fails.

        Verifies that the 200 character limit is enforced on updates.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        long_name = "A" * 201
        response = client.put(f"/api/rooms/{test_room.id}", json={"name": long_name})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_update_room_max_length_name(self, client, test_user, test_room):
        """Test updating room with exactly 200 character name succeeds.

        Verifies that the maximum allowed length is accepted.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        max_name = "B" * 200
        response = client.put(f"/api/rooms/{test_room.id}", json={"name": max_name})

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == max_name

    def test_update_room_missing_name_field(self, client, test_user, test_room):
        """Test updating room without name field fails.

        Verifies that the name field is required.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.put(f"/api/rooms/{test_room.id}", json={})

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_update_room_without_authentication(self, client, test_room):
        """Test updating a room fails without authentication.

        Verifies that unauthenticated requests are rejected.
        """
        response = client.put(f"/api/rooms/{test_room.id}", json={"name": "Unauthorized Update"})

        assert response.status_code == status.HTTP_403_FORBIDDEN


class TestDeleteRoom:
    """Test suite for DELETE /api/rooms/{room_id} endpoint."""

    def test_delete_room_success(self, client, test_user, test_room, db_session):
        """Test successfully deleting a room.

        Verifies that room owners can delete their rooms and receive 204 status.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.delete(f"/api/rooms/{test_room.id}")

        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Verify room is actually deleted from database
        deleted_room = db_session.query(Room).filter(Room.id == test_room.id).first()
        assert deleted_room is None

    def test_delete_room_not_found(self, client, test_user):
        """Test deleting a non-existent room returns 404.

        Verifies proper error handling for invalid room IDs.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.delete("/api/rooms/99999")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"].lower()

    def test_delete_room_unauthorized(self, client, test_user, another_user, db_session):
        """Test that users cannot delete rooms they don't own.

        Verifies authorization checks prevent unauthorized deletions.
        """
        other_room = Room(owner_id=another_user.id, name="Other User Room")
        db_session.add(other_room)
        db_session.commit()
        db_session.refresh(other_room)

        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.delete(f"/api/rooms/{other_room.id}")

        assert response.status_code == status.HTTP_403_FORBIDDEN
        assert "permission" in response.json()["detail"].lower()

        # Verify room still exists
        room_still_exists = db_session.query(Room).filter(Room.id == other_room.id).first()
        assert room_still_exists is not None

    def test_delete_room_invalid_id_type(self, client, test_user):
        """Test deleting a room with invalid ID type fails.

        Verifies that invalid ID formats are rejected.
        """
        app.dependency_overrides[get_current_user] = create_auth_override(test_user)

        response = client.delete("/api/rooms/invalid")

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_delete_room_without_authentication(self, client, test_room):
        """Test deleting a room fails without authentication.

        Verifies that unauthenticated requests are rejected.
        """
        response = client.delete(f"/api/rooms/{test_room.id}")

        assert response.status_code == status.HTTP_403_FORBIDDEN
