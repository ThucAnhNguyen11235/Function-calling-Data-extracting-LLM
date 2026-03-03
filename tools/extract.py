from pydantic import BaseModel
from typing import List
import re

class NameAddressPairs(BaseModel):
    names: List[str]
    addresses: List[str]

def extract_name_address_pairs(text: str):
    """
    Extract names and addresses from text and return JSON with keys:
    - names: List[str]
    - addresses: List[str]

    Supports patterns like:
      "John Doe lives at 123 Elm Street, Springfield."
      "Jane Smith resides at 456 Oak Avenue, Lakeview."
    """
    # name: 2+ capitalized words; address: everything up to the period
    pattern = re.compile(
        r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)\s+(?:lives|resides)\s+at\s+([^\.]+)\.",
        re.M
    )
    matches = pattern.findall(text)

    result = NameAddressPairs(
        names=[n.strip() for n, _ in matches],
        addresses=[a.strip() for _, a in matches],
    )

    # Return as plain dict so it prints nicely / is JSON serializable
    return result.model_dump()