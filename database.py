

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-10ffc0cda3254bba9bd3102b26e06102-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5NTUyNTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MzkzLWFjMDEtNzQ2ZS1hNmE0LThhNDE3NDFkNzVjZSJdfSwicnciOnsibnMiOlsiMDE5ZDQzOTMtYWMwMS03NDZlLWE2YTQtOGE0MTc0MWQ3NWNlIl19fSwicmlkIjoiZGM3MzQzNmUtMzY5ZS00NGUxLTg2OTItNzRmOWY1MTNiYThjIn0.9_2R9ZhY4AEHgGgiLyP8bmMUdbDuYivnFd6pl6IZk3-jUz3bbsTmjr32x402_m1B2fFLSlCnzLZ9emJh2OrjAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

