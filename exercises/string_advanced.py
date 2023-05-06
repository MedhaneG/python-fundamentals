"""Advanced string exercises."""
from typing import List


def longest_palindrome_substring(s: str) -> str:
    """Find longest palindromic substring."""
    if len(s) < 2:
        return s
    start, max_len = 0, 1
    def expand(l, r):
        nonlocal start, max_len
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if r - l + 1 > max_len:
                start = l
                max_len = r - l + 1
            l -= 1
            r += 1
    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)
    return s[start:start + max_len]


def group_anagrams(words: List[str]) -> List[List[str]]:
    """Group words that are anagrams of each other."""
    from collections import defaultdict
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word.lower()))
        groups[key].append(word)
    return list(groups.values())


def longest_common_prefix(strs: List[str]) -> str:
    """Find longest common prefix."""
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def zigzag_conversion(s: str, num_rows: int) -> str:
    """Convert string to zigzag pattern."""
    if num_rows <= 1 or num_rows >= len(s):
        return s
    rows = [""] * num_rows
    idx, step = 0, 1
    for ch in s:
        rows[idx] += ch
        if idx == 0:
            step = 1
        elif idx == num_rows - 1:
            step = -1
        idx += step
    return "".join(rows)
