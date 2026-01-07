#!/usr/bin/env python3
"""
Test script to verify JWT authentication functionality
"""
import os
import jwt
import sys
from datetime import datetime, timedelta

def test_jwt_functionality():
    """Test JWT creation and verification functionality"""

    print("Testing JWT Authentication Functionality...")

    # Load the secret from environment
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        print("❌ BETTER_AUTH_SECRET not found in environment")
        print("Using default secret for testing...")
        secret = "55e553315f1ad618e0d3d3794fee0b66744aff26a4a6046d401c4ab25e0bc6b6"

    print(f"✅ Using secret: {secret[:10]}...")

    # Create a test token
    try:
        payload = {
            "sub": "test_user_123",
            "email": "test@example.com",
            "name": "Test User",
            "exp": datetime.utcnow() + timedelta(hours=1),
            "iat": datetime.utcnow()
        }

        token = jwt.encode(payload, secret, algorithm="HS256")
        print(f"✅ Created test JWT token: {token[:50]}...")

        # Verify the token
        decoded_payload = jwt.decode(token, secret, algorithms=["HS256"])
        print(f"✅ Verified JWT token successfully")
        print(f"   Token payload: {decoded_payload}")

        # Check if the user_id (sub) is in the payload
        user_id = decoded_payload.get("sub")
        if user_id:
            print(f"✅ User ID extracted: {user_id}")
        else:
            print("❌ No user ID found in token")
            return False

    except Exception as e:
        print(f"❌ JWT functionality test failed: {e}")
        return False

    print("\n✅ JWT authentication functionality is working correctly!")
    print("\nThe authentication system should work as follows:")
    print("- Client sends request with Authorization: Bearer <token>")
    print("- FastAPI extracts the token via HTTPBearer()")
    print("- verify_jwt_token() decodes and validates the token")
    print("- verify_user_access() ensures URL user_id matches token's user_id")

    return True

def test_env_loading():
    """Test if environment variables are loaded properly"""
    print("\nTesting environment variable loading...")

    # Check if dotenv is available and .env file exists
    try:
        from dotenv import load_dotenv
        env_file = ".env"
        if os.path.exists(env_file):
            load_dotenv(env_file)
            print("✅ .env file loaded successfully")
        else:
            print("⚠️  .env file not found in current directory")
    except ImportError:
        print("⚠️  python-dotenv not available, environment variables may not load from .env file")

    secret = os.getenv("BETTER_AUTH_SECRET")
    if secret:
        print(f"✅ BETTER_AUTH_SECRET found: {secret[:10]}...")
        return True
    else:
        print("❌ BETTER_AUTH_SECRET not found in environment")
        return False

if __name__ == "__main__":
    # Change to the backend directory to ensure .env is loaded
    import pathlib
    os.chdir(pathlib.Path(__file__).parent)

    env_ok = test_env_loading()
    jwt_ok = test_jwt_functionality()

    if env_ok and jwt_ok:
        print("\n🎉 Authentication system is properly configured!")
        print("\nTo run the server with authentication working:")
        print("cd backend && python -m uvicorn src.main:app --reload --env-file .env")
        sys.exit(0)
    else:
        print("\n❌ Authentication system has issues that need to be fixed.")
        sys.exit(1)