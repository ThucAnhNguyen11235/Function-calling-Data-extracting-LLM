import sqlite3

DB = "extracted.db"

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

def execute_sql(sql: str):
    """Run read-only SQL queries."""
    if not sql.strip().lower().startswith("select"):
        return {"error": "Only SELECT allowed."}
    with sqlite3.connect(DB) as conn:
        cur = conn.execute(sql)
        rows = cur.fetchall()
    return {"rows": rows}