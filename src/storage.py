import sqlite3
from pathlib import path

DB_PATH = Path(__file__).resolve().parent.parent / "seen_jobs.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """create a table if not exists seen_jobs (
            job_id text primary key,
            title text,
            first_seen text default current_timestamp
        )"""
    )
    return conn

def is_new(conn, job_id):
    row = conn.execute(
        "select 1 from seen_jobs where job_id = ?" (job_id,)
    ).fetchone()
    return row is None

def mark_seen(conn, job_id, title):
    conn.execute(
        "insert or ignore into seen_jobs (job_id, title) values (?, ?)",
        (job_id, title),
    )
    conn.commit()