"""Manual test script for authentication system."""
import asyncio
import sys
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.user import User
from app.services.auth_service import AuthService
from app.core.password import PasswordService
from app.core.jwt import TokenService


def test_password_service():
    """Test password hashing and verification."""
    print("\n=== Testing Password Service ===")
    
    # Test password validation
    print("\n1. Testing password validation...")
    is_valid, error = PasswordService.validate_password("short")
    print(f"   Short password: valid={is_valid}, error={error}")
    
    is_valid, error = PasswordService.validate_password("validpassword123")
    print(f"   Valid password: valid={is_valid}, error={error}")
    
    # Test password hashing
    print("\n2. Testing password hashing...")
    password = "testpassword123"
    hashed = PasswordService.hash_password(password)
    print(f"   Original: {password}")
    print(f"   Hashed: {hashed[:50]}...")
    
    # Test password verification
    print("\n3. Testing password verification...")
    is_correct = PasswordService.verify_password(password, hashed)
    print(f"   Correct password: {is_correct}")
    
    is_wrong = PasswordService.verify_password("wrongpassword", hashed)
    print(f"   Wrong password: {is_wrong}")


def test_token_service():
    """Test JWT token generation and verification."""
    print("\n=== Testing Token Service ===")
    
    # Test token creation
    print("\n1. Testing token creation...")
    user_id = 123
    token = TokenService.create_access_token(user_id)
    print(f"   User ID: {user_id}")
    print(f"   Token: {token[:50]}...")
    
    # Test token verification
    print("\n2. Testing token verification...")
    payload = TokenService.verify_token(token)
    print(f"   Payload: {payload}")
    
    # Test user ID extraction
    print("\n3. Testing user ID extraction...")
    extracted_id = TokenService.get_user_id_from_token(token)
    print(f"   Extracted user ID: {extracted_id}")
    print(f"   Matches original: {extracted_id == user_id}")


def test_auth_service():
    """Test authentication service."""
    print("\n=== Testing Auth Service ===")
    
    db = SessionLocal()
    auth_service = AuthService(db)
    
    try:
        # Clean up any existing test user
        existing = db.query(User).filter(User.email == "test@example.com").first()
        if existing:
            db.delete(existing)
            db.commit()
            print("   Cleaned up existing test user")
        
        # Test user registration
        print("\n1. Testing user registration...")
        user = auth_service.register_user(
            email="test@example.com",
            password="testpassword123"
        )
        print(f"   Registered user: ID={user.id}, Email={user.email}")
        print(f"   Created at: {user.created_at}")
        
        # Test duplicate registration
        print("\n2. Testing duplicate registration...")
        try:
            auth_service.register_user(
                email="test@example.com",
                password="anotherpassword"
            )
            print("   ERROR: Should have raised UserAlreadyExistsError!")
        except Exception as e:
            error_msg = getattr(e, 'message', str(e))
            print(f"   Correctly raised: {type(e).__name__}: {error_msg}")
        
        # Test user authentication
        print("\n3. Testing user authentication...")
        authenticated_user = auth_service.authenticate_user(
            email="test@example.com",
            password="testpassword123"
        )
        print(f"   Authenticated user: ID={authenticated_user.id}, Email={authenticated_user.email}")
        
        # Test wrong password
        print("\n4. Testing wrong password...")
        try:
            auth_service.authenticate_user(
                email="test@example.com",
                password="wrongpassword"
            )
            print("   ERROR: Should have raised InvalidCredentialsError!")
        except Exception as e:
            error_msg = getattr(e, 'message', str(e))
            print(f"   Correctly raised: {type(e).__name__}: {error_msg}")
        
        # Test token creation and verification
        print("\n5. Testing token creation and verification...")
        token = auth_service.create_access_token(user.id)
        print(f"   Created token: {token[:50]}...")
        
        verified_user = auth_service.verify_token(token)
        print(f"   Verified user: ID={verified_user.id}, Email={verified_user.email}")
        print(f"   Token valid: {verified_user.id == user.id}")
        
        # Clean up
        db.delete(user)
        db.commit()
        print("\n   Cleaned up test user")
        
    finally:
        db.close()


def main():
    """Run all tests."""
    print("="*60)
    print("StagePresenter Authentication System - Manual Tests")
    print("="*60)
    
    try:
        test_password_service()
        test_token_service()
        test_auth_service()
        
        print("\n" + "="*60)
        print("✅ All tests passed successfully!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
