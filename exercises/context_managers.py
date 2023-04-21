"""Context manager exercises."""
import time
import tempfile
import os
from contextlib import contextmanager


class Timer:
    """Time a code block."""
    def __init__(self, label=""):
        self.label = label
        self.elapsed = 0.0

    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.elapsed = time.perf_counter() - self._start
        if self.label:
            print(f"{self.label}: {self.elapsed:.4f}s")


class TempDir:
    """Temporary directory context manager."""
    def __init__(self, prefix="tmp_"):
        self.prefix = prefix
        self.path = None

    def __enter__(self):
        self.path = tempfile.mkdtemp(prefix=self.prefix)
        return self.path

    def __exit__(self, *args):
        import shutil
        if self.path and os.path.exists(self.path):
            shutil.rmtree(self.path)


@contextmanager
def suppress(*exceptions):
    """Suppress specified exceptions."""
    try:
        yield
    except exceptions:
        pass


@contextmanager
def atomic_write(filepath):
    """Write file atomically."""
    tmp = filepath + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            yield f
        os.replace(tmp, filepath)
    except Exception:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise
