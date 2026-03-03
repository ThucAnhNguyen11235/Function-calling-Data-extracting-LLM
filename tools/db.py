import os
import sqlite3

# Always point to workshop/extracted.db (same folder as main.py)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE_DIR, "data/extracted.db")

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS customer_information(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          agent_name TEXT,
          customer_email TEXT,
          customer_order TEXT,
          customer_phone TEXT,
          customer_sentiment TEXT
        );
        """)
        conn.commit()

def execute_sql(sql: str):
    init_db()
    s = sql.strip().lower()
    if not s.startswith("select"):
        return {"error": "Only SELECT allowed."}

    with sqlite3.connect(DB) as conn:
        cur = conn.execute(sql)
        rows = cur.fetchall()
    return {"rows": rows, "db_path": DB}