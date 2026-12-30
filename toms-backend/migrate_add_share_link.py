import os
import sqlite3

from dotenv import load_dotenv

load_dotenv()

DATABASE_PATH = os.getenv("DATABASE_PATH", "./toms.db")

conn = sqlite3.connect(DATABASE_PATH)
cur = conn.cursor()

for column, col_type in [
    ("email", "TEXT"),
    ("first_shared_at", "TEXT"),
    ("share_link", "TEXT"),
]:
    try:
        cur.execute(f"ALTER TABLE clients ADD COLUMN {column} {col_type}")
    except sqlite3.OperationalError:
        pass  # already exists

conn.commit()
conn.close()
print("Migration complete.")