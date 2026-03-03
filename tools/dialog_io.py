# tools/dialog_io.py
import os
from typing import Any, Dict

def load_dialog_file(filepath: str = "data/dialog.txt") -> Dict[str, Any]:
    """
    Load a dialogue file from your project folder.
    Default: data/dialog.txt
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base_dir, filepath)

    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()

    return {"filepath": full_path, "dialogue": content}