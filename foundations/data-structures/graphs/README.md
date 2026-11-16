# Day 9 — Graph Traversal: BFS and DFS

## 9. What Is Graph Traversal?

Graph traversal is the process of visiting vertices in a graph systematically.

The two main traversal algorithms are:

- **BFS (Breadth-First Search):** Explores neighbours level by level.
- **DFS (Depth-First Search):** Explores one path as deeply as possible before backtracking.

Both algorithms use a `visited` set to avoid processing vertices more than once.

## 10. Breadth-First Search (BFS)

BFS uses a **Queue (FIFO — First In, First Out)**.

It explores all immediate neighbours before moving to the next level.

Python implementation:

```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        current = queue.popleft()
        print(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

## 11. Depth-First Search (DFS)

DFS uses a **Stack (LIFO — Last In, First Out)**.

It explores one path deeply before backtracking.

Python implementation:

```python
def dfs(graph, start):
    visited = set()
    stack = [start]

    while stack:
        current = stack.pop()

        if current not in visited:
            visited.add(current)
            print(current)

            for neighbor in reversed(graph[current]):
                if neighbor not in visited:
                    stack.append(neighbor)
```

Using `reversed()` ensures that the first neighbour in the adjacency list is explored first.

## 12. BFS vs. DFS

| Property | BFS | DFS |
|---|---|---|
| Data structure | Queue | Stack |
| Processing order | Level by level | Deepest path first |
| Shortest path in unweighted graph | Guaranteed | Not guaranteed |
| Time complexity | O(V + E) | O(V + E) |
| Space complexity | O(V) | O(V) |

Where:
- V = Number of vertices.
- E = Number of edges.

These complexities assume an adjacency-list representation.

## 13. When to Use BFS and DFS

**BFS:**
- Finding the shortest path in an unweighted graph.
- Exploring nodes by distance from a starting vertex.
- Finding nearby connections.

**DFS:**
- Exploring all reachable vertices.
- Detecting cycles.
- Finding connected components.
- Exploring directory structures.
- Solving maze and backtracking problems.

## 14. Key Takeaways

- BFS uses a queue and follows FIFO.
- DFS uses a stack and follows LIFO.
- Both algorithms use a visited set.
- BFS finds shortest paths in unweighted graphs.
- DFS explores deeply before backtracking.
- Both have O(V + E) time complexity with adjacency lists.
- A traversal starting from one vertex only visits vertices reachable from that starting vertex.