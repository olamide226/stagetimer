"""Room request and response schemas."""

from datetime import datetime

from pydantic import BaseModel, Field


class RoomCreateRequest(BaseModel):
    """Request schema for room creation."""

    name: str = Field(..., min_length=1, max_length=200, description="Room name (1-200 characters)")


class RoomUpdateRequest(BaseModel):
    """Request schema for room update."""

    name: str = Field(..., min_length=1, max_length=200, description="Room name (1-200 characters)")


class RoomResponse(BaseModel):
    """Response schema for room data."""

    id: int = Field(..., description="Room ID")
    owner_id: int = Field(..., description="Owner user ID")
    name: str = Field(..., description="Room name")
    created_at: datetime = Field(..., description="Room creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        """Pydantic configuration."""

        from_attributes = True


class RoomListResponse(BaseModel):
    """Response schema for list of rooms."""

    rooms: list[RoomResponse] = Field(..., description="List of rooms")
    total: int = Field(..., description="Total number of rooms")
