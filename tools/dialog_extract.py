# tools/dialogue_extract.py
import re
from typing import Any, Dict

def extract_customer_fields(dialogue: str) -> Dict[str, Any]:
    """
    Extract one record from a customer support dialogue.
    Returns: {"records":[{agent_name, customer_email, customer_order, customer_phone, customer_sentiment}]}
    """
    text = dialogue or ""

    agent_name = ""
    m = re.search(r"Agent:\s*(?:Hi,?\s*this is|Hello,?\s*this is|My name is)\s+([A-Za-z]+)", text, re.I)
    if m:
        agent_name = m.group(1).strip()

    email = ""
    m = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    if m:
        email = m.group(0)

    phone = ""
    m = re.search(r"(\+\d{1,2}\s*)?\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}", text)
    if m:
        phone = m.group(0)

    order = ""
    m = re.search(r"(order|order number|order #)\s*[:#]?\s*([A-Za-z0-9-]{4,})", text, re.I)
    if m:
        order = m.group(2)

    lower = text.lower()
    if any(w in lower for w in ["frustrated", "angry", "upset", "annoyed", "can't", "cannot", "not working"]):
        sentiment = "frustrated"
    elif any(w in lower for w in ["happy", "thanks", "thank you", "great", "awesome", "resolved"]):
        sentiment = "happy"
    else:
        sentiment = "frustrated"  # always must have a value

    return {
        "records": [{
            "agent_name": agent_name,
            "customer_email": email,
            "customer_order": order,
            "customer_phone": phone,
            "customer_sentiment": sentiment,
        }]
    }