import os
import sqlite3

from dotenv import load_dotenv

load_dotenv()

DATABASE_PATH = os.getenv("DATABASE_PATH", "./toms.db")

conn = sqlite3.connect(DATABASE_PATH)
cur = conn.cursor()
try:
    cur.execute("ALTER TABLE breakdowns ADD COLUMN vehicle_type TEXT")
except sqlite3.OperationalError:
    pass
conn.commit()
conn.close()
print("Migration complete.")