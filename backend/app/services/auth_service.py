"""Authentication service for user registration, login, and token verification."""
from sqlalchemy.orm import Session
from typing import Optional
from app.models.user import User
from app.core.password import PasswordService
from app.core.jwt import TokenService
from app.core.exceptions import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    TokenExpiredError,
    ValidationError,
)


class AuthService:
    """Service for authentication operations.
    
    Handles user registration, login, and token verification.
    Implements secure password hashing and JWT token management.
    """

    def __init__(self, db: Session):
        """Initialize authentication service.
        
        Args:
            db: SQLAlchemy database session
        """
        self.db = db

    def register_user(self, email: str, password: str) -> User:
        """Register a new user.
        
        Args:
            email: User email address
            password: Plain text password
            
        Returns:
            Created User object
            
        Raises:
            UserAlreadyExistsError: If email is already registered
            ValidationError: If email or password is invalid
        """
        # Validate email format
        if not User.validate_email(email):
            raise ValidationError("Invalid email format")
        
        # Check if user already exists
        existing_user = self.db.query(User).filter(User.email == email).first()
        if existing_user:
            raise UserAlreadyExistsError(f"User with email {email} already exists")
        
        # Validate and hash password
        is_valid, error_message = PasswordService.validate_password(password)
        if not is_valid:
            raise ValidationError(error_message)
        
        password_hash = PasswordService.hash_password(password)
        
        # Create new user
        user = User(
            email=email,
            password_hash=password_hash
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user

    def authenticate_user(self, email: str, password: str) -> User:
        """Authenticate a user with email and password.
        
        Args:
            email: User email address
            password: Plain text password
            
        Returns:
            User object if authentication successful
            
        Raises:
            InvalidCredentialsError: If email or password is incorrect
        """
        # Find user by email
        user = self.db.query(User).filter(User.email == email).first()
        if not user:
            raise InvalidCredentialsError("Invalid email or password")
        
        # Verify password
        if not PasswordService.verify_password(password, user.password_hash):
            raise InvalidCredentialsError("Invalid email or password")
        
        return user

    def verify_token(self, token: str) -> Optional[User]:
        """Verify a JWT token and return the associated user.
        
        Args:
            token: JWT token string
            
        Returns:
            User object if token is valid
            None if token is invalid
            
        Raises:
            TokenExpiredError: If token is expired
        """
        payload = TokenService.verify_token(token)
        if not payload:
            return None
        
        user_id = payload.get("user_id")
        if not user_id:
            return None
        
        # Get user from database
        user = self.db.query(User).filter(User.id == user_id).first()
        return user

    def create_access_token(self, user_id: int) -> str:
        """Create an access token for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            JWT access token string
        """
        return TokenService.create_access_token(user_id)
