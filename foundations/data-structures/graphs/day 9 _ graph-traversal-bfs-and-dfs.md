# Day 9 — Graph Traversal: BFS and DFS

Graph traversal means visiting vertices in a graph.

Two common traversal algorithms are:
- Breadth-First Search (BFS)
- Depth-First Search (DFS)

## 1. Example Graph

```text
        A
       / \
      B   C
      |   |
      D---E
       \ /
        F
```

Adjacency list:

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "E"],
    "D": ["B", "E", "F"],
    "E": ["C", "D", "F"],
    "F": ["D", "E"]
}
```

## 2. Breadth-First Search (BFS)

BFS explores a graph level by level.

It uses a **queue (FIFO)**:

First In, First Out.

The algorithm:
1. Start at a vertex.
2. Mark it as visited.
3. Add it to the queue.
4. Remove the first vertex from the queue.
5. Visit its unvisited neighbors and add them to the queue.
6. Repeat until the queue is empty.

### Python Implementation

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

Example:

```python
bfs(graph, "A")
```

Output:

```text
A
B
C
D
E
F
```

### Complexity

- Time: `O(V + E)`
- Space: `O(V)`

BFS is useful for:
- Finding the shortest path in an unweighted graph.
- Finding all vertices reachable from a starting vertex.
- Exploring networks level by level.

## 3. Depth-First Search (DFS)

DFS explores one path as deeply as possible before backtracking.

It uses a **stack (LIFO)**:

Last In, First Out.

The algorithm:
1. Start at a vertex.
2. Add it to the stack.
3. Remove the top vertex.
4. If it has not been visited, mark it as visited.
5. Add its unvisited neighbors to the stack.
6. Repeat until the stack is empty.

### Python Implementation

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

Example:

```python
dfs(graph, "A")
```

Output:

```text
A
B
D
E
C
F
```

The `reversed()` function controls the order in which neighbors are pushed onto the stack.

### Complexity

- Time: `O(V + E)`
- Space: `O(V)`

DFS is useful for:
- Detecting cycles.
- Exploring connected components.
- Topological sorting.
- Exploring paths and solving maze-like problems.

## 4. BFS vs DFS

| Feature | BFS | DFS |
|---|---|---|
| Data structure | Queue | Stack |
| Principle | FIFO | LIFO |
| Exploration | Level by level | Deep first |
| Shortest path | Yes, in unweighted graphs | Not guaranteed |
| Time complexity | O(V + E) | O(V + E) |
| Space complexity | O(V) | O(V) |

## 5. Important Concepts

**Visited set**

The visited set prevents:
- Visiting the same vertex repeatedly.
- Infinite loops in cyclic graphs.
- Unnecessary processing.

Marking a vertex as visited when it is added to the BFS queue prevents duplicate queue entries.

**Disconnected graphs**

BFS and DFS starting from one vertex only visit vertices reachable from that starting vertex.

Disconnected components require additional traversal starting from another unvisited vertex.
