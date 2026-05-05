"""Password hashing and verification utilities."""
import bcrypt
from typing import Optional


class PasswordService:
    """Service for password hashing and verification using bcrypt.
    
    Uses bcrypt with cost factor 12 for secure password hashing.
    Implements password validation to ensure minimum security requirements.
    """
    
    # Bcrypt cost factor (number of rounds)
    COST_FACTOR = 12
    
    # Minimum password length
    MIN_PASSWORD_LENGTH = 8

    @staticmethod
    def validate_password(password: str) -> tuple[bool, Optional[str]]:
        """Validate password meets security requirements.
        
        Args:
            password: Plain text password to validate
            
        Returns:
            Tuple of (is_valid, error_message)
            - (True, None) if password is valid
            - (False, error_message) if password is invalid
        """
        if not password:
            return False, "Password cannot be empty"
        
        if len(password) < PasswordService.MIN_PASSWORD_LENGTH:
            return False, f"Password must be at least {PasswordService.MIN_PASSWORD_LENGTH} characters long"
        
        return True, None

    @staticmethod
    def hash_password(password: str) -> str:
        """Hash a password using bcrypt with cost factor 12.
        
        Args:
            password: Plain text password to hash
            
        Returns:
            Bcrypt hashed password as a string
            
        Raises:
            ValueError: If password doesn't meet validation requirements
        """
        # Validate password first
        is_valid, error_message = PasswordService.validate_password(password)
        if not is_valid:
            raise ValueError(error_message)
        
        # Generate salt and hash password
        salt = bcrypt.gensalt(rounds=PasswordService.COST_FACTOR)
        password_bytes = password.encode('utf-8')
        hashed = bcrypt.hashpw(password_bytes, salt)
        
        # Return as string for database storage
        return hashed.decode('utf-8')

    @staticmethod
    def verify_password(password: str, password_hash: str) -> bool:
        """Verify a password against a bcrypt hash.
        
        Args:
            password: Plain text password to verify
            password_hash: Bcrypt hash to verify against
            
        Returns:
            True if password matches hash, False otherwise
        """
        if not password or not password_hash:
            return False
        
        try:
            password_bytes = password.encode('utf-8')
            hash_bytes = password_hash.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hash_bytes)
        except Exception:
            # Handle any bcrypt errors (invalid hash format, etc.)
            return False
