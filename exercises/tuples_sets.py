"""Tuple and set exercises."""
from typing import Set, FrozenSet, List


def find_common(*sets: Set) -> Set:
    """Find elements common to all sets."""
    if not sets:
        return set()
    result = sets[0].copy()
    for s in sets[1:]:
        result &= s
    return result


def symmetric_diff_multi(*sets: Set) -> Set:
    """Elements appearing in exactly one set."""
    from collections import Counter
    counts = Counter()
    for s in sets:
        for elem in s:
            counts[elem] += 1
    return {e for e, c in counts.items() if c == 1}


def power_set(s: Set) -> Set[FrozenSet]:
    """Generate power set."""
    items = list(s)
    n = len(items)
    result = set()
    for i in range(2 ** n):
        subset = frozenset(items[j] for j in range(n) if i & (1 << j))
        result.add(subset)
    return result


def tuple_records():
    """Using named tuples for structured data."""
    from collections import namedtuple
    Student = namedtuple("Student", ["name", "gpa", "major"])
    students = [
        Student("Alice", 3.9, "CS"),
        Student("Bob", 3.5, "Math"),
        Student("Carol", 3.8, "CS"),
    ]
    cs_students = [s for s in students if s.major == "CS"]
    top = max(students, key=lambda s: s.gpa)
    return cs_students, top
