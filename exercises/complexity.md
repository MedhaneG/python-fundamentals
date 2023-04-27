# Algorithm Complexity Analysis

## Time Complexities

| Algorithm | Best | Average | Worst |
|-----------|------|---------|-------|
| Bubble Sort | O(n) | O(n^2) | O(n^2) |
| Insertion Sort | O(n) | O(n^2) | O(n^2) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n^2) |
| Binary Search | O(1) | O(log n) | O(log n) |
| BFS/DFS | O(V+E) | O(V+E) | O(V+E) |
| Dijkstra | O((V+E)log V) | - | O((V+E)log V) |

## Space Complexities

- Merge Sort: O(n)
- Quick Sort: O(log n) average stack depth
- BFS: O(V) for queue
- DFS: O(V) for stack
- DP problems: typically O(n*m) for 2D table

## Big-O Rules
1. Drop constants: O(2n) -> O(n)
2. Drop lower terms: O(n^2 + n) -> O(n^2)
3. Different inputs = different variables
4. Sequential steps add, nested steps multiply
