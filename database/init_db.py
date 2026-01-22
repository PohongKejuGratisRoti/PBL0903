import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "databases"

DB_DIR.mkdir(exist_ok=True)

for db_name in ["db1.sqlite", "db2.sqlite"]:
    db_path = DB_DIR / db_name
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT NOT NULL,
            model TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)
    conn.close()

print("Databases ready.")
