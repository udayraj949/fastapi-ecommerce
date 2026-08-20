from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql://postgres:uday1234@localhost:1107/telusko"
engine= create_engine(db_url)
SessionLocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)


