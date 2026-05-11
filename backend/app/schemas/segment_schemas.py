"""Segment request and response schemas."""

from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class SegmentCreateRequest(BaseModel):
    """Request schema for segment creation."""

    title: str = Field(..., min_length=1, max_length=200, description="Segment title (1-200 characters)")
    duration_seconds: int | None = Field(None, ge=0, description="Duration in seconds (null for count-up timer)")
    lyrics: str | None = Field(None, max_length=5000, description="Lyrics or script text (max 5000 characters)")
    notes: str | None = Field(None, max_length=1000, description="Internal notes (max 1000 characters)")

    @field_validator('title')
    @classmethod
    def validate_title(cls, v: str) -> str:
        """Validate and strip title."""
        stripped = v.strip()
        if not 1 <= len(stripped) <= 200:
            raise ValueError("Title must be between 1 and 200 characters")
        return stripped


class SegmentUpdateRequest(BaseModel):
    """Request schema for segment update."""

    title: str | None = Field(None, min_length=1, max_length=200, description="Segment title (1-200 characters)")
    duration_seconds: int | None = Field(None, ge=0, description="Duration in seconds (null for count-up timer)")
    lyrics: str | None = Field(None, max_length=5000, description="Lyrics or script text (max 5000 characters)")
    notes: str | None = Field(None, max_length=1000, description="Internal notes (max 1000 characters)")

    @field_validator('title')
    @classmethod
    def validate_title(cls, v: str | None) -> str | None:
        """Validate and strip title if provided."""
        if v is None:
            return None
        stripped = v.strip()
        if not 1 <= len(stripped) <= 200:
            raise ValueError("Title must be between 1 and 200 characters")
        return stripped


class SegmentReorderRequest(BaseModel):
    """Request schema for segment reordering."""

    segment_ids: list[int] = Field(..., min_length=1, description="Ordered list of segment IDs")


class SegmentResponse(BaseModel):
    """Response schema for segment data."""

    id: int = Field(..., description="Segment ID")
    room_id: int = Field(..., description="Room ID this segment belongs to")
    title: str = Field(..., description="Segment title")
    duration_seconds: int | None = Field(None, description="Duration in seconds (null for count-up)")
    lyrics: str | None = Field(None, description="Lyrics or script text")
    notes: str | None = Field(None, description="Internal notes")
    position: int = Field(..., description="Position in segment list (0-indexed)")
    created_at: datetime = Field(..., description="Segment creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        """Pydantic configuration."""

        from_attributes = True


class SegmentListResponse(BaseModel):
    """Response schema for list of segments."""

    segments: list[SegmentResponse] = Field(..., description="List of segments ordered by position")
    total: int = Field(..., description="Total number of segments")
