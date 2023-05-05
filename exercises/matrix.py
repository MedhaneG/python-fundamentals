"""Matrix operations."""
from typing import List

Matrix = List[List[float]]


def create_matrix(rows: int, cols: int, fill: float = 0) -> Matrix:
    """Create a matrix filled with a value."""
    return [[fill] * cols for _ in range(rows)]


def transpose(m: Matrix) -> Matrix:
    """Transpose a matrix."""
    if not m:
        return []
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def multiply(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two matrices."""
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])
    if cols_a != rows_b:
        raise ValueError("Incompatible matrix dimensions")
    result = create_matrix(rows_a, cols_b)
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]
    return result


def rotate_90(m: Matrix) -> Matrix:
    """Rotate matrix 90 degrees clockwise."""
    return [list(row) for row in zip(*m[::-1])]


def spiral_order(m: Matrix) -> List[float]:
    """Return elements in spiral order."""
    if not m:
        return []
    result = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(m[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(m[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(m[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(m[r][left])
            left += 1
    return result
