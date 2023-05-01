# Python Fundamentals

A comprehensive collection of Python exercises covering core concepts through advanced topics.
Inspired by Exercism-style deliberate practice.

## Topics

| Module | Description |
|--------|-------------|
| `strings` | String manipulation, encoding, compression |
| `lists` | List operations, sliding window, merge |
| `dictionaries` | Dict ops, grouping, deep access |
| `tuples_sets` | Set operations, power sets, named tuples |
| `recursion` | Factorial, fibonacci, tree traversal |
| `trees` | Binary trees, BST validation, traversals |
| `higher_order` | Map, filter, reduce, compose |
| `decorators` | Timer, retry, cache, singleton |
| `oop_basics` | Classes, properties, encapsulation |
| `oop_inheritance` | Abstract classes, polymorphism |
| `design_patterns` | Singleton, factory, observer |
| `file_io` | Reading, writing, searching files |
| `parsers` | CSV, JSON parsing and serialization |
| `exceptions` | Custom exception hierarchy |
| `error_handling` | Result type, safe operations |
| `context_managers` | Timer, temp dirs, atomic writes |
| `sorting` | Bubble, insertion, merge, quicksort |
| `searching` | Binary search, rotated arrays |
| `graphs` | BFS, DFS, Dijkstra, cycle detection |
| `dynamic_programming` | LCS, knapsack, coin change, LIS |
| `generators` | Infinite sequences, lazy evaluation |
| `async_examples` | Concurrency, producer-consumer |
| `regex_exercises` | Pattern matching, parsing |
| `validation` | Chainable validators |
| `cli_utils` | Argument parsing, formatting |

## Running

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=exercises --cov-report=html

# Type checking
mypy exercises/

# Formatting
black exercises/ tests/
```

## License
MIT
