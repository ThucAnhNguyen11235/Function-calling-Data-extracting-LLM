# tools/db.py
import os
import sqlite3
from typing import Any, Dict

# Project root = folder containing main.py
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data/extracted.db")
TABLE_NAME = "customer_information"

SCHEMA_SQL = f"""
CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_name TEXT,
    customer_email TEXT,
    customer_order TEXT,
    customer_phone TEXT,
    customer_sentiment TEXT
);
"""

def initialize_db() -> Dict[str, Any]:
    """Create SQLite DB + customer_information table if missing."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(SCHEMA_SQL)
        conn.commit()
    return {"status": "ok", "db_path": DB_PATH, "table": TABLE_NAME}

def execute_sql(sql: str) -> Dict[str, Any]:
    """Run read-only SQL queries (SELECT only)."""
    initialize_db()
    s = (sql or "").strip()
    if not s.lower().startswith("select"):
        return {"error": "Only SELECT queries are allowed.", "db_path": DB_PATH}

    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(s)
        rows = cur.fetchall()

    return {"rows": rows, "db_path": DB_PATH}