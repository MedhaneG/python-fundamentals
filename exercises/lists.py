"""List manipulation exercises."""
from typing import List


def flatten(nested: List) -> List:
    """Flatten a nested list structure."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: List, size: int) -> List[List]:
    """Split a list into chunks of given size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def deduplicate(lst: List) -> List:
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def rotate(lst: List, k: int) -> List:
    """Rotate list to the right by k positions."""
    if not lst:
        return []
    k = k % len(lst)
    return lst[-k:] + lst[:-k] if k else lst[:]
