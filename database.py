

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0c6d95c0ee06439d854931c20a668df2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIxOTQwMDgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWM5ZWZlLTc1MDEtNzhkYy1iNzgxLTQxYzA2MjVkYzM1ZiJdfSwicnciOnsibnMiOlsiMDE5YzllZmUtNzUwMS03OGRjLWI3ODEtNDFjMDYyNWRjMzVmIl19fSwicmlkIjoiYzU3YmI5NTgtMWRhZi00MzM3LTg1NDEtMGM1MDk4NTU4N2I4In0.pQsUvAdHH5bNArV-vZ_HrGN-yhWGGelJUD0Vm8q7HJjBSofDI77uQYSh9Z_ngxH86mlJhQdQ5t_NJUj60EUNCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

