from fastapi import FastAPI
from models import Note
import database

app = FastAPI()


@app.get("/")
def root():
    return {"message": "API is working"}


@app.post("/notes")
def create_note(note: Note):
    database.add_note(note.text)
    return {"status": "note added"}


@app.get("/notes")
def read_notes():
    notes = database.get_notes()
    return {"notes": notes}
