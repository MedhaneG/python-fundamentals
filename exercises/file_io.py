"""File I/O exercises."""
import os
from pathlib import Path
from typing import List


def read_lines(filepath: str) -> List[str]:
    """Read file, return stripped lines."""
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f]


def write_lines(filepath: str, lines: List[str]) -> int:
    """Write lines to file."""
    with open(filepath, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    return len(lines)


def count_lines(filepath: str) -> dict:
    """Count total, blank, and code lines."""
    total = blank = 0
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            total += 1
            if line.strip() == "":
                blank += 1
    return {"total": total, "blank": blank, "code": total - blank}


def find_in_files(directory: str, pattern: str) -> List[dict]:
    """Search for pattern in all files."""
    results = []
    for root, _, files in os.walk(directory):
        for fname in files:
            fpath = os.path.join(root, fname)
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    for i, line in enumerate(f, 1):
                        if pattern in line:
                            results.append({"file": fpath, "line": i, "content": line.strip()})
            except (UnicodeDecodeError, PermissionError):
                continue
    return results


def safe_write(filepath: str, content: str) -> bool:
    """Atomic write using temp file."""
    tmp = filepath + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
        os.replace(tmp, filepath)
        return True
    except OSError:
        if os.path.exists(tmp):
            os.remove(tmp)
        return False
