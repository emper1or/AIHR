"""Script to reset user password."""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from app.auth.utils import get_password_hash

def reset_password(email: str, new_password: str):
    """Reset user password."""
    with Session(engine) as db:
        # Find user
        statement = select(User).where(User.email == email)
        user = db.exec(statement).first()
        
        if not user:
            print(f"❌ User with email '{email}' not found!")
            return False
        
        # Hash new password
        try:
            hashed_password = get_password_hash(new_password)
            user.hashed_password = hashed_password
            db.add(user)
            db.commit()
            db.refresh(user)
            
            print(f"✓ Password reset successfully for {email}")
            return True
        except Exception as e:
            print(f"❌ Error resetting password: {e}")
            db.rollback()
            return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Reset user password")
    parser.add_argument("--email", required=True, help="User email")
    parser.add_argument("--password", required=True, help="New password")
    
    args = parser.parse_args()
    
    reset_password(args.email, args.password)

