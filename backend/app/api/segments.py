"""Segment API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, get_db
from app.models.user import User
from app.schemas.segment_schemas import (
    SegmentCreateRequest,
    SegmentListResponse,
    SegmentReorderRequest,
    SegmentResponse,
    SegmentUpdateRequest,
)
from app.services.room_service import RoomService
from app.services.segment_service import (
    ReorderError,
    SegmentNotFoundError,
    SegmentService,
)
from app.core.exceptions import (
    RoomNotFoundError,
    UnauthorizedError,
    ValidationError,
)

router = APIRouter(prefix="/api", tags=["segments"])


@router.get("/rooms/{room_id}/segments", response_model=SegmentListResponse)
async def list_segments(
    room_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SegmentListResponse:
    """List all segments in a room.

    Args:
        room_id: Room ID
        db: Database session
        current_user: Authenticated user

    Returns:
        SegmentListResponse with list of segments

    Raises:
        HTTPException: 404 if room not found, 403 if not authorized
    """
    try:
        # Verify room exists and user has access
        room_service = RoomService(db)
        room = room_service.get_room(room_id)

        # For now, only owner can view segments (can be extended later)
        if room.owner_id != current_user.id:
            raise UnauthorizedError("You do not have permission to view this room's segments")

        # Get segments
        segment_service = SegmentService(db)
        segments = segment_service.list_room_segments(room_id)

        return SegmentListResponse(
            segments=[SegmentResponse.model_validate(seg) for seg in segments],
            total=len(segments),
        )

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))


@router.post("/rooms/{room_id}/segments", response_model=SegmentResponse, status_code=status.HTTP_201_CREATED)
async def create_segment(
    room_id: int,
    request: SegmentCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SegmentResponse:
    """Create a new segment in a room.

    Args:
        room_id: Room ID
        request: Segment creation request
        db: Database session
        current_user: Authenticated user

    Returns:
        SegmentResponse with created segment

    Raises:
        HTTPException: 404 if room not found, 403 if not authorized, 400 if validation fails
    """
    try:
        # Verify room exists and user is owner
        room_service = RoomService(db)
        room = room_service.get_room(room_id)

        if room.owner_id != current_user.id:
            raise UnauthorizedError("You do not have permission to create segments in this room")

        # Create segment
        segment_service = SegmentService(db)
        segment = segment_service.create_segment(
            room_id=room_id,
            title=request.title,
            duration_seconds=request.duration_seconds,
            lyrics=request.lyrics,
            notes=request.notes,
        )

        return SegmentResponse.model_validate(segment)

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.put("/segments/{segment_id}", response_model=SegmentResponse)
async def update_segment(
    segment_id: int,
    request: SegmentUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SegmentResponse:
    """Update a segment.

    Args:
        segment_id: Segment ID
        request: Segment update request
        db: Database session
        current_user: Authenticated user

    Returns:
        SegmentResponse with updated segment

    Raises:
        HTTPException: 404 if segment not found, 403 if not authorized, 400 if validation fails
    """
    try:
        # Get segment and verify ownership
        segment_service = SegmentService(db)
        segment = segment_service.get_segment(segment_id)

        room_service = RoomService(db)
        room = room_service.get_room(segment.room_id)

        if room.owner_id != current_user.id:
            raise UnauthorizedError("You do not have permission to update this segment")

        # Update segment (only include non-None fields)
        update_data = request.model_dump(exclude_unset=True)
        updated_segment = segment_service.update_segment(segment_id, **update_data)

        return SegmentResponse.model_validate(updated_segment)

    except SegmentNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/segments/{segment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_segment(
    segment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> None:
    """Delete a segment.

    Args:
        segment_id: Segment ID
        db: Database session
        current_user: Authenticated user

    Raises:
        HTTPException: 404 if segment not found, 403 if not authorized
    """
    try:
        # Get segment and verify ownership
        segment_service = SegmentService(db)
        segment = segment_service.get_segment(segment_id)

        room_service = RoomService(db)
        room = room_service.get_room(segment.room_id)

        if room.owner_id != current_user.id:
            raise UnauthorizedError("You do not have permission to delete this segment")

        # Delete segment
        segment_service.delete_segment(segment_id)

    except SegmentNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))


@router.post("/rooms/{room_id}/segments/reorder", response_model=SegmentListResponse)
async def reorder_segments(
    room_id: int,
    request: SegmentReorderRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SegmentListResponse:
    """Reorder segments in a room.

    Args:
        room_id: Room ID
        request: Segment reorder request with ordered segment IDs
        db: Database session
        current_user: Authenticated user

    Returns:
        SegmentListResponse with reordered segments

    Raises:
        HTTPException: 404 if room not found, 403 if not authorized, 400 if reorder fails
    """
    try:
        # Verify room exists and user is owner
        room_service = RoomService(db)
        room = room_service.get_room(room_id)

        if room.owner_id != current_user.id:
            raise UnauthorizedError("You do not have permission to reorder segments in this room")

        # Reorder segments
        segment_service = SegmentService(db)
        segments = segment_service.reorder_segments(room_id, request.segment_ids)

        return SegmentListResponse(
            segments=[SegmentResponse.model_validate(seg) for seg in segments],
            total=len(segments),
        )

    except RoomNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ReorderError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
