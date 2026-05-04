

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-147609f5ac054e308699427ddf3c1c52-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc4ODY3NjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMjRmLTA0MDEtN2MyNi1hN2M5LWFhMjEzYzgzM2VjMyJdfSwicnciOnsibnMiOlsiMDE5ZGYyNGYtMDQwMS03YzI2LWE3YzktYWEyMTNjODMzZWMzIl19fSwicmlkIjoiMzEzZjdiNjctZmUyNC00ZWU5LThkNjktNjk0NjEzODBkNzc1In0.s_Ym4QoyLbDgp8JF5GaSX7WrB-FUVQt6QKemqngBZiUIAktepAcyoxShw-n3ewPHb0y8kicbXIL0p884pdAEBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

