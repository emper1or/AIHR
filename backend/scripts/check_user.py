"""Script to check user in database."""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from app.auth.utils import verify_password

def check_user(email: str, password: str):
    """Check if user exists and password is correct."""
    with Session(engine) as db:
        # Find user
        statement = select(User).where(User.email == email)
        user = db.exec(statement).first()
        
        if not user:
            print(f"❌ User with email '{email}' not found!")
            print("\nAvailable users:")
            all_users = db.exec(select(User)).all()
            for u in all_users:
                print(f"  - {u.email} (active: {u.is_active})")
            return False
        
        print(f"✓ User found: {user.email}")
        print(f"  Full name: {user.full_name}")
        print(f"  Role: {user.role}")
        print(f"  Active: {user.is_active}")
        print(f"  Hashed password: {user.hashed_password[:50]}...")
        
        if not user.is_active:
            print("❌ User is not active!")
            return False
        
        # Check password
        print(f"\nVerifying password...")
        try:
            is_valid = verify_password(password, user.hashed_password)
            if is_valid:
                print("✓ Password is correct!")
                return True
            else:
                print("❌ Password is incorrect!")
                return False
        except Exception as e:
            print(f"❌ Error verifying password: {e}")
            return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Check user credentials")
    parser.add_argument("--email", required=True, help="User email")
    parser.add_argument("--password", required=True, help="User password")
    
    args = parser.parse_args()
    
    check_user(args.email, args.password)

