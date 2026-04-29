

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-09fcc68d536a4bb791864a0381ea0190-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc0NTcwNTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRkOGIyLTEzMDEtN2I5My05M2M1LTRkNjIyNzI2ZjRjMSJdfSwicnciOnsibnMiOlsiMDE5ZGQ4YjItMTMwMS03YjkzLTkzYzUtNGQ2MjI3MjZmNGMxIl19fSwicmlkIjoiOWQ5MjNiYjgtOGM5Ni00ZmMwLWJiOWItYzU4NTNjZDc3MWEyIn0.F9UFzQ61LlPgTdycXP8frpYI-ctKmg_VExgH-7mJw0zFKCYxGB3syL925vZbUU535zvWY5uQq9hZUqUNwPw4CQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

