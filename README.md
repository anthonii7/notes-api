# Notes API

Module 5 exercise: FastAPI connected to a SQLite database with SQLAlchemy, so notes are still there after the server restarts.

```
notes-api/
├── app/
│   ├── main.py          ← creates the tables and the app
│   ├── database.py      ← engine, SessionLocal, Base, get_db()
│   ├── models/
│   │   └── note.py      ← Note table (SQLAlchemy)
│   ├── schemas/
│   │   └── note.py      ← NoteCreate, NoteResponse (Pydantic)
│   └── routers/
│       └── notes.py     ← the 4 endpoints
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs. A `notes.db` file shows up in the folder the first time it runs.

| Method | Path | Does |
|---|---|---|
| POST | `/notes` | Create a note (201) |
| GET | `/notes` | List notes, filter with `?category=school` and/or `?is_pinned=true` |
| GET | `/notes/{note_id}` | One note, or 404 |
| DELETE | `/notes/{note_id}` | Delete a note (204), or 404 |

## Checking that it persists

1. Create a couple of notes in /docs
2. Stop the server with Ctrl+C
3. Start it again with `uvicorn app.main:app --reload`
4. GET /notes: the notes are still there because they're saved in `notes.db`
