"""Room API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.exceptions import (
    RoomNotFoundError,
    UnauthorizedError,
    ValidationError,
)
from app.database import get_db
from app.models.user import User
from app.schemas.room_schemas import (
    RoomCreateRequest,
    RoomListResponse,
    RoomResponse,
    RoomUpdateRequest,
)
from app.services.room_service import RoomService

router = APIRouter(prefix="/api/rooms", tags=["rooms"])


@router.get("", response_model=RoomListResponse)
async def list_rooms(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """List all rooms owned by the current user.

    Args:
        current_user: Authenticated user from JWT token
        db: Database session

    Returns:
        List of rooms with total count
    """
    room_service = RoomService(db)
    rooms = room_service.list_user_rooms(current_user.id)

    return RoomListResponse(
        rooms=[RoomResponse.model_validate(room) for room in rooms], total=len(rooms)
    )


@router.post("", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
async def create_room(
    request: RoomCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a new room.

    Args:
        request: Room creation data (name)
        current_user: Authenticated user from JWT token
        db: Database session

    Returns:
        Created room data

    Raises:
        HTTPException 400: If validation fails
    """
    room_service = RoomService(db)

    try:
        room = room_service.create_room(owner_id=current_user.id, name=request.name)

        return RoomResponse.model_validate(room)

    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message) from e


@router.get("/{room_id}", response_model=RoomResponse)
async def get_room(
    room_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    """Get room details by ID.

    Args:
        room_id: Room ID
        current_user: Authenticated user from JWT token
        db: Database session

    Returns:
        Room data

    Raises:
        HTTPException 404: If room not found
    """
    room_service = RoomService(db)

    try:
        room = room_service.get_room(room_id)
        return RoomResponse.model_validate(room)

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message) from e


@router.put("/{room_id}", response_model=RoomResponse)
async def update_room(
    room_id: int,
    request: RoomUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update a room's name.

    Args:
        room_id: Room ID
        request: Room update data (name)
        current_user: Authenticated user from JWT token
        db: Database session

    Returns:
        Updated room data

    Raises:
        HTTPException 404: If room not found
        HTTPException 403: If user is not the room owner
        HTTPException 400: If validation fails
    """
    room_service = RoomService(db)

    try:
        room = room_service.update_room(room_id=room_id, name=request.name, user_id=current_user.id)

        return RoomResponse.model_validate(room)

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message) from e
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message) from e
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message) from e


@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_room(
    room_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    """Delete a room.

    Args:
        room_id: Room ID
        current_user: Authenticated user from JWT token
        db: Database session

    Returns:
        No content (204)

    Raises:
        HTTPException 404: If room not found
        HTTPException 403: If user is not the room owner
    """
    room_service = RoomService(db)

    try:
        room_service.delete_room(room_id=room_id, user_id=current_user.id)

        return None

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message) from e
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message) from e
