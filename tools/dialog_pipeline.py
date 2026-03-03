from dataclasses import dataclass
import sqlite3

DB = "extracted.db"

@dataclass
class Record:
    agent_name: str
    customer_email: str
    customer_order: str
    customer_phone: str
    customer_sentiment: str

def insert_records(records: list[dict]):
    """Insert extracted customer records into DB."""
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

        for r in records:
            conn.execute("""
              INSERT INTO customer_information
              (agent_name, customer_email, customer_order, customer_phone, customer_sentiment)
              VALUES (?, ?, ?, ?, ?)
            """, (
                r.get("agent_name",""),
                r.get("customer_email",""),
                r.get("customer_order",""),
                r.get("customer_phone",""),
                r.get("customer_sentiment",""),
            ))
        conn.commit()

    return {"inserted": len(records)}