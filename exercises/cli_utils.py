"""CLI argument parsing exercises."""
import argparse
import sys
from typing import List, Optional


def create_parser() -> argparse.ArgumentParser:
    """Create a sample CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Python Fundamentals CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest="command")

    # Run tests
    test_parser = subparsers.add_parser("test", help="Run exercises")
    test_parser.add_argument("module", nargs="?", help="Module to test")
    test_parser.add_argument("-v", "--verbose", action="store_true")

    # List exercises
    list_parser = subparsers.add_parser("list", help="List exercises")
    list_parser.add_argument("--topic", choices=["strings", "lists", "oop", "algo"])

    # Benchmark
    bench_parser = subparsers.add_parser("bench", help="Benchmark")
    bench_parser.add_argument("algorithm", help="Algorithm to benchmark")
    bench_parser.add_argument("-n", "--size", type=int, default=1000)
    bench_parser.add_argument("-r", "--runs", type=int, default=5)

    return parser


def parse_key_value_args(args: List[str]) -> dict:
    """Parse key=value style arguments."""
    result = {}
    for arg in args:
        if "=" in arg:
            key, value = arg.split("=", 1)
            result[key.strip()] = value.strip()
    return result


def format_table(headers: List[str], rows: List[List[str]], padding: int = 2) -> str:
    """Format data as an ASCII table."""
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))

    sep = "+" + "+".join("-" * (w + padding) for w in widths) + "+"
    lines = [sep]

    header_line = "|" + "|".join(
        f" {h:<{w}} " for h, w in zip(headers, widths)
    ) + "|"
    lines.append(header_line)
    lines.append(sep)

    for row in rows:
        line = "|" + "|".join(
            f" {str(c):<{w}} " for c, w in zip(row, widths)
        ) + "|"
        lines.append(line)
    lines.append(sep)
    return "\n".join(lines)
