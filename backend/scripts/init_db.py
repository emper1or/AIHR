"""Script to initialize database tables."""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.database import engine, SQLModel
from sqlalchemy import text

# Import all models to register them with SQLModel.metadata
from app.models.user import User
from app.models.vacancy import Vacancy
from app.models.candidate import Candidate, Resume, MatchScore
from app.models.pipeline import PipelineStage

def initialize_database():
    """Initialize database with all tables."""
    print("Initializing database...")
    
    # Enable pgvector extension first
    try:
        with engine.connect() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
            conn.commit()
        print("✓ pgvector extension enabled")
    except Exception as e:
        print(f"⚠ Warning: Could not enable pgvector extension: {e}")
        print("  (This is OK if pgvector is not available)")
    
    # Create all tables
    print("Creating tables...")
    SQLModel.metadata.create_all(engine)
    
    # Verify tables were created
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_type = 'BASE TABLE'
            ORDER BY table_name;
        """))
        tables = [row[0] for row in result]
        
        if tables:
            print(f"✓ Created {len(tables)} tables:")
            for table in tables:
                print(f"  - {table}")
        else:
            print("⚠ Warning: No tables found after creation")
    
    print("✓ Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()

