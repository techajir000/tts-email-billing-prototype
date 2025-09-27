import sqlite3
from pathlib import Path
import datetime

DB_PATH = Path("data/billable_ledger.sqlite")

def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    return conn

def init_db():
    """
    Create the entries table if it does not exist.
    Returns path to DB as string.
    """
    conn = _connect()
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        client_id TEXT,
        matter TEXT,
        activity TEXT,
        duration_minutes REAL,
        source_file TEXT,
        notes TEXT
    )
    """)
    conn.commit()
    conn.close()
    return str(DB_PATH)

def add_entry(client_id, matter, activity, duration_minutes, source_file="", notes=""):
    """
    Add a billable entry. Returns the inserted row id.
    """
    conn = _connect()
    c = conn.cursor()
    ts = datetime.datetime.utcnow().isoformat() + "Z"
    c.execute("""
        INSERT INTO entries (timestamp, client_id, matter, activity, duration_minutes, source_file, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (ts, client_id, matter, activity, duration_minutes, source_file, notes))
    conn.commit()
    rowid = c.lastrowid
    conn.close()
    return rowid

def list_entries(limit=100):
    conn = _connect()
    c = conn.cursor()
    c.execute("SELECT id, timestamp, client_id, matter, activity, duration_minutes, source_file, notes FROM entries ORDER BY id DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return rows
