from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Notes API")

# Data model
class Note(BaseModel):
    title: str
    content: str
    tags: Optional[List[str]] = []

# In-memory storage
notes_db = {}

@app.get("/")
def root():
    return {"message": "Welcome to the Notes API!"}

@app.post("/notes")
def create_note(note: Note):
    note_id = len(notes_db) + 1
    notes_db[note_id] = note
    return {"id": note_id, "note": note}

@app.get("/notes")
def get_notes():
    return notes_db

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes_db[note_id]

@app.put("/notes/{note_id}")
def update_note(note_id: int, updated_note: Note):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    notes_db[note_id] = updated_note
    return {"id": note_id, "note": updated_note}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    deleted = notes_db.pop(note_id)
    return {"message": "Note deleted", "note": deleted}