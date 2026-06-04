from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import sqlite3, json, time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for local testing
    allow_methods=["*"],
    allow_headers=["*"],
)

# SQLite Database
conn = sqlite3.connect('events.db', check_same_thread=False)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts INTEGER,
  type TEXT,
  data TEXT
)
""")
conn.commit()

@app.post("/events")
async def post_event(req: Request):
    payload = await req.json()
    ts = payload.get('ts', int(time.time()*1000))
    typ = payload.get('type', 'unknown')
    data = json.dumps(payload)
    c.execute("INSERT INTO events (ts, type, data) VALUES (?, ?, ?)", (ts, typ, data))
    conn.commit()
    return {"status": "ok"}
