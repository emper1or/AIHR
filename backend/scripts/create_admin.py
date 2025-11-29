"""Script to create admin user."""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User, UserRole
from app.auth.utils import get_password_hash


def create_admin(email: str, password: str, full_name: str = "Admin User"):
    """Create an admin user."""
    with Session(engine) as db:
        # Check if user already exists
        try:
            statement = select(User).where(User.email == email)
            existing_user = db.exec(statement).first()
            
            if existing_user:
                print(f"User with email {email} already exists!")
                return
        except Exception as e:
            # If table doesn't exist, we'll create the user anyway
            print(f"⚠ Warning: Could not check existing user: {e}")
            print("  Attempting to create user anyway...")
        
        # Create admin user
        hashed_password = get_password_hash(password)
        admin = User(
            email=email,
            full_name=full_name,
            role=UserRole.ADMIN,
            hashed_password=hashed_password,
            is_active=True,
        )
        
        db.add(admin)
        db.commit()
        db.refresh(admin)
        
        print(f"Admin user created successfully!")
        print(f"Email: {email}")
        print(f"Full Name: {full_name}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Create admin user")
    parser.add_argument("--email", required=True, help="Admin email")
    parser.add_argument("--password", required=True, help="Admin password")
    parser.add_argument("--name", default="Admin User", help="Admin full name")
    
    args = parser.parse_args()
    
    create_admin(args.email, args.password, args.name)

