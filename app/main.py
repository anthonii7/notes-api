from fastapi import FastAPI

from app.database import Base, engine
from app.models import note  # imported so Base knows about the Note table
from app.routers import notes

# make the tables if they don't exist yet
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notes API", description="Notes saved in a SQLite database")

app.include_router(notes.router)


@app.get("/")
def root():
    return {"app": "Notes API", "docs": "/docs"}
