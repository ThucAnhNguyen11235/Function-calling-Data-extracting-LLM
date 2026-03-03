from dataclasses import dataclass
import sqlite3

@dataclass
class Record:
    agent_name: str
    customer_email: str
    customer_order: str
    customer_phone: str
    customer_sentiment: str


from tools.db import DB, initialize_db

def insert_records(records=None, **kwargs):
    initialize_db()

    if records is None:
        records = kwargs.get("records")

    if records is None:
        return {"error": "missing records"}

    if isinstance(records, dict):
        records = [records]

    with sqlite3.connect(DB) as conn:
        for r in records:
            sent = (r.get("customer_sentiment", "") or "").strip().lower()
            if sent not in {"happy", "frustrated"}:
                sent = "frustrated"

            conn.execute("""
              INSERT INTO customer_information
              (agent_name, customer_email, customer_order, customer_phone, customer_sentiment)
              VALUES (?, ?, ?, ?, ?)
            """, (
                r.get("agent_name",""),
                r.get("customer_email",""),
                r.get("customer_order",""),
                r.get("customer_phone",""),
                sent,
            ))
        conn.commit()

        total = conn.execute("SELECT COUNT(*) FROM customer_information").fetchone()[0]

    return {"inserted": len(records), "total_rows_now": total, "db_path": DB}