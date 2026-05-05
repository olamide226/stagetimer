"""JWT token generation and verification utilities."""
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from app.config import settings


class TokenService:
    """Service for JWT token generation and verification.
    
    Uses python-jose for JWT operations with HS256 algorithm.
    Tokens expire after 7 days (configurable via settings).
    """

    @staticmethod
    def create_access_token(user_id: int, expires_delta: Optional[timedelta] = None) -> str:
        """Create a JWT access token for a user.
        
        Args:
            user_id: User ID to encode in the token
            expires_delta: Optional custom expiration time delta
                         Defaults to ACCESS_TOKEN_EXPIRE_MINUTES from settings
            
        Returns:
            Encoded JWT token as a string
        """
        # Calculate expiration time
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )
        
        # Create token payload
        payload: Dict[str, Any] = {
            "user_id": user_id,
            "exp": expire,
            "iat": datetime.now(timezone.utc),
        }
        
        # Encode and return token
        encoded_jwt = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM
        )
        return encoded_jwt

    @staticmethod
    def verify_token(token: str) -> Optional[Dict[str, Any]]:
        """Verify and decode a JWT token.
        
        Args:
            token: JWT token string to verify
            
        Returns:
            Decoded token payload as a dictionary if valid
            None if token is invalid or expired
        """
        try:
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=[settings.ALGORITHM]
            )
            return payload
        except JWTError:
            # Token is invalid, expired, or malformed
            return None

    @staticmethod
    def get_user_id_from_token(token: str) -> Optional[int]:
        """Extract user ID from a JWT token.
        
        Args:
            token: JWT token string
            
        Returns:
            User ID if token is valid, None otherwise
        """
        payload = TokenService.verify_token(token)
        if payload:
            return payload.get("user_id")
        return None
