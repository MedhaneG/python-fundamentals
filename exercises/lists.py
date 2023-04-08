"""List manipulation exercises."""
from typing import List
from collections import deque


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
    """Remove duplicates preserving order. Handles unhashable types."""
    seen_hash = set()
    seen_list = []
    result = []
    for item in lst:
        try:
            h = hash(item)
            if h not in seen_hash:
                seen_hash.add(h)
                result.append(item)
        except TypeError:
            if item not in seen_list:
                seen_list.append(item)
                result.append(item)
    return result


def rotate(lst: List, k: int) -> List:
    """Rotate list to the right by k positions."""
    if not lst:
        return []
    k = k % len(lst)
    return lst[-k:] + lst[:-k] if k else lst[:]


def find_pairs_with_sum(lst: List[int], target: int) -> List[tuple]:
    """Find all pairs that sum to target."""
    seen = set()
    pairs = []
    for num in lst:
        complement = target - num
        if complement in seen:
            pairs.append((min(num, complement), max(num, complement)))
        seen.add(num)
    return sorted(set(pairs))


def merge_sorted(lst1: List[int], lst2: List[int]) -> List[int]:
    """Merge two sorted lists."""
    result = []
    i = j = 0
    while i < len(lst1) and j < len(lst2):
        if lst1[i] <= lst2[j]:
            result.append(lst1[i])
            i += 1
        else:
            result.append(lst2[j])
            j += 1
    result.extend(lst1[i:])
    result.extend(lst2[j:])
    return result


def sliding_window_max(lst: List[int], k: int) -> List[int]:
    """Find maximum in each sliding window of size k."""
    if not lst or k <= 0:
        return []
    dq = deque()
    result = []
    for i, val in enumerate(lst):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and lst[dq[-1]] <= val:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(lst[dq[0]])
    return result
