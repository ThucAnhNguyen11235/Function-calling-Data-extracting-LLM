# tools/knowledge.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List
import sqlite3

from tools.db import DB_PATH, TABLE_NAME, initialize_db

@dataclass
class Record:
    agent_name: str
    customer_email: str
    customer_order: str
    customer_phone: str
    customer_sentiment: str  # must be 'happy' or 'frustrated'

def update_knowledge(records=None, **kwargs):
    # tolerate common wrong keys
    if records is None:
        records = kwargs.get("record") or kwargs.get("data") or kwargs.get("results")

    if records is None:
        return {"error": "update_knowledge called without 'records'.", "received_kwargs": kwargs}

    if isinstance(records, dict):
        records = [records]

    # ... keep your existing insert logic using 'records' list ...
    """
    Insert a list of record dicts into customer_information.
    (Tool-friendly version of Lesson 6 update_knowledge.)
    """
    initialize_db()

    sql = f"""
    INSERT INTO {TABLE_NAME}
    (agent_name, customer_email, customer_order, customer_phone, customer_sentiment)
    VALUES (?, ?, ?, ?, ?)
    """

    inserted = 0
    with sqlite3.connect(DB_PATH) as conn:
        for r in records:
            sent = (r.get("customer_sentiment", "") or "").strip().lower()
            if sent not in {"happy", "frustrated"}:
                sent = "frustrated"

            conn.execute(sql, (
                r.get("agent_name", "") or "",
                r.get("customer_email", "") or "",
                r.get("customer_order", "") or "",
                r.get("customer_phone", "") or "",
                sent,
            ))
            inserted += 1

        conn.commit()
        total = conn.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}").fetchone()[0]

    return {"inserted": inserted, "total_rows_now": total, "db_path": DB_PATH}