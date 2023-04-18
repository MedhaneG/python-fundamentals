"""CSV and JSON parsing utilities."""
import csv
import json
from typing import List, Dict, Any
from io import StringIO
from pathlib import Path


def parse_csv(text: str) -> List[Dict[str, str]]:
    """Parse CSV string to list of dicts."""
    return list(csv.DictReader(StringIO(text)))


def parse_csv_file(filepath: str) -> List[Dict[str, str]]:
    """Parse CSV file to list of dicts."""
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def to_csv(data: List[Dict[str, Any]]) -> str:
    """Convert list of dicts to CSV string."""
    if not data:
        return ""
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    return out.getvalue()


def read_json(filepath: str) -> Any:
    """Read JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath: str, data: Any, indent: int = 2):
    """Write JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def flatten_json(data: dict, prefix: str = "") -> Dict[str, Any]:
    """Flatten nested dict to dot-notation keys."""
    items = {}
    for k, v in data.items():
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            items.update(flatten_json(v, key))
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if isinstance(item, dict):
                    items.update(flatten_json(item, f"{key}[{i}]"))
                else:
                    items[f"{key}[{i}]"] = item
        else:
            items[key] = v
    return items
