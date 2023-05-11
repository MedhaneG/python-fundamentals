"""Interval problems."""
from typing import List, Tuple

Interval = List[int]  # [start, end]


def merge_intervals(intervals: List[Interval]) -> List[Interval]:
    """Merge overlapping intervals."""
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0][:]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def insert_interval(intervals: List[Interval], new: Interval) -> List[Interval]:
    """Insert and merge a new interval."""
    result = []
    i = 0
    n = len(intervals)
    # Add all before
    while i < n and intervals[i][1] < new[0]:
        result.append(intervals[i])
        i += 1
    # Merge overlapping
    while i < n and intervals[i][0] <= new[1]:
        new[0] = min(new[0], intervals[i][0])
        new[1] = max(new[1], intervals[i][1])
        i += 1
    result.append(new)
    # Add remaining
    while i < n:
        result.append(intervals[i])
        i += 1
    return result


def can_attend_all(intervals: List[Interval]) -> bool:
    """Check if a person can attend all meetings (no overlap)."""
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    return True
