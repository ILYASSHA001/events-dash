import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "orbit.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            organiser TEXT NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT,
            start_time TEXT,
            end_time TEXT,
            venue TEXT,
            country TEXT DEFAULT 'SG',
            category TEXT DEFAULT 'ncs',
            format TEXT NOT NULL,
            topic TEXT,
            fee TEXT NOT NULL,
            description TEXT NOT NULL,
            badge TEXT,
            banner TEXT,
            registration_url TEXT,
            contact TEXT,
            visit_count INTEGER NOT NULL DEFAULT 0,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def create_event(event):
    conn = get_db_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO events (
                title,
                organiser,
                start_date,
                end_date,
                start_time,
                end_time,
                venue,
                country,
                category,
                format,
                topic,
                fee,
                description,
                badge,
                banner,
                registration_url,
                contact
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event["title"],
            event["organiser"],
            event["start_date"],
            event.get("end_date"),
            event.get("start_time"),
            event.get("end_time"),
            event.get("venue"),
            "SG",
            "ncs",
            event["format"],
            event.get("topic"),
            event["fee"],
            event["description"],
            event.get("badge"),
            event.get("banner"),
            event.get("registration_url"),
            event.get("contact")
        ))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()

def get_events():
    conn = get_db_connection()

    try:
        rows = conn.execute("""
            SELECT * FROM events
            WHERE category = 'ncs'
            ORDER BY start_date ASC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()    

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")