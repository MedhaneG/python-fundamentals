"""Dictionary operations exercises."""
from typing import Dict, List, Any
from collections import Counter, defaultdict


def invert_dict(d: Dict) -> Dict:
    """Invert keys and values."""
    return {v: k for k, v in d.items()}


def merge_dicts(*dicts: Dict) -> Dict:
    """Merge multiple dicts, later values override."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def group_by(items: List[Dict], key: str) -> Dict[str, List[Dict]]:
    """Group list of dicts by a key."""
    groups = defaultdict(list)
    for item in items:
        groups[item.get(key, "unknown")].append(item)
    return dict(groups)


def deep_get(d: Dict, path: str, default=None) -> Any:
    """Get nested value using dot notation."""
    keys = path.split(".")
    current = d
    for k in keys:
        if isinstance(current, dict) and k in current:
            current = current[k]
        else:
            return default
    return current


def word_frequency(text: str) -> Dict[str, int]:
    """Count word frequency in text."""
    words = text.lower().split()
    return dict(Counter(words))
