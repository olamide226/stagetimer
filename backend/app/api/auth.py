"""Authentication API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.auth_service import AuthService
from app.schemas.auth_schemas import (
    UserRegisterRequest,
    UserLoginRequest,
    AuthResponse,
    UserResponse,
    TokenResponse,
)
from app.core.exceptions import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    ValidationError,
)

router = APIRouter(prefix="/api/auth", tags=["authentication"])


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(
    request: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    """Register a new user.
    
    Args:
        request: User registration data (email and password)
        db: Database session
        
    Returns:
        User data and access token
        
    Raises:
        HTTPException 409: If user already exists
        HTTPException 400: If validation fails
    """
    auth_service = AuthService(db)
    
    try:
        # Register user
        user = auth_service.register_user(
            email=request.email,
            password=request.password
        )
        
        # Create access token
        access_token = auth_service.create_access_token(user.id)
        
        # Return user data and token
        return AuthResponse(
            user=UserResponse.model_validate(user),
            access_token=access_token,
            token_type="bearer"
        )
    
    except UserAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=e.message
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=e.message
        )


@router.post("/login", response_model=AuthResponse)
async def login(
    request: UserLoginRequest,
    db: Session = Depends(get_db)
):
    """Authenticate a user and return access token.
    
    Args:
        request: User login credentials (email and password)
        db: Database session
        
    Returns:
        User data and access token
        
    Raises:
        HTTPException 401: If credentials are invalid
    """
    auth_service = AuthService(db)
    
    try:
        # Authenticate user
        user = auth_service.authenticate_user(
            email=request.email,
            password=request.password
        )
        
        # Create access token
        access_token = auth_service.create_access_token(user.id)
        
        # Return user data and token
        return AuthResponse(
            user=UserResponse.model_validate(user),
            access_token=access_token,
            token_type="bearer"
        )
    
    except InvalidCredentialsError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=e.message
        )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout():
    """Logout a user.
    
    Note: Since we're using stateless JWT tokens, logout is handled client-side
    by removing the token from storage. This endpoint exists for API completeness
    and future token blacklisting implementation.
    
    Returns:
        No content (204)
    """
    # In a stateless JWT system, logout is handled client-side
    # Future enhancement: implement token blacklisting with Redis
    return None
