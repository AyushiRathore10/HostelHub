from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Database connection URL
DATABASE_URL = f"mysql+pymysql://root:{os.getenv('DB_PASSWORD')}@localhost/hosteldata"

# Create database engine
engine = create_engine(DATABASE_URL)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all models
Base = declarative_base()

# Dependency — get database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
