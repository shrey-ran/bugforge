import os
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# Fallback to SQLite for local testing if POSTGRES_URL is not set
DATABASE_URL = os.getenv("POSTGRES_URL", "sqlite:///./jira_bridge.db")

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class BugTicket(Base):
    __tablename__ = "bugs"

    id = Column(Integer, primary_key=True, index=True)
    issue_key = Column(String, unique=True, index=True)
    summary = Column(String)
    description = Column(Text, nullable=True)
    state = Column(String, default="PENDING") # PENDING, ANALYZING, READY
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
