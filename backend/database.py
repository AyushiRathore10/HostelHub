from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# .env file se password padho
load_dotenv()

# Database ka address
DATABASE_URL = f"mysql+pymysql://root:{os.getenv('DB_PASSWORD')}@localhost/hosteldata"

# Engine banao
engine = create_engine(DATABASE_URL)

# Session banao
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class
Base = declarative_base()

# Har API call ke liye database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
