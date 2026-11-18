# Graphs

## Overview

A graph is a non-linear data structure used to represent relationships and connections between objects.

Graphs are commonly used in:
- Computer networks
- Social networks
- Navigation and routing systems
- Cloud infrastructure
- Data pipelines
- Recommendation systems

A graph consists of:
- **Vertices (V):** The nodes or objects.
- **Edges (E):** The connections between vertices.

Mathematically:

`G = (V, E)`

---

# Day 8 — Introduction to Graphs

## 1. Directed and Undirected Graphs

### Undirected Graph

An undirected graph represents a mutual relationship.

If A is connected to B, B is also connected to A.

Example:
- Frankfurt ↔ Berlin

### Directed Graph

A directed graph represents a one-way relationship.

If A points to B, B does not automatically point to A.

Example:
- A server sends data to another server, but the reverse connection is not necessarily represented.

## 2. Weighted and Unweighted Graphs

### Unweighted Graph

Edges represent connections without numerical costs.

Example:
- Whether two servers are connected.

### Weighted Graph

Edges contain numerical values representing something such as:
- Distance
- Latency
- Cost
- Time

A graph can independently be directed or undirected and weighted or unweighted.

## 3. Graph Representation

Two common ways to represent graphs are adjacency lists and adjacency matrices.

### Adjacency List

An adjacency list stores each vertex and its neighboring vertices.

Example:

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
```

Advantages:
- Memory-efficient for sparse graphs.
- Easy to iterate over neighboring vertices.

Space complexity: `O(V + E)`

Checking whether an edge exists requires searching the relevant neighbor list: `O(degree)`.

### Adjacency Matrix

An adjacency matrix uses a two-dimensional structure to represent connections.

Example:

```text
    A B C D
A   0 1 1 0
B   1 0 0 1
C   1 0 0 1
D   0 1 1 0
```

- `1` means an edge exists.
- `0` means no edge exists.

Advantages:
- Checking whether an edge exists takes `O(1)` time.
- Useful for dense graphs.

Space complexity: `O(V²)`

## 4. Sparse and Dense Graphs

**Sparse graph:**
- Has relatively few edges.
- Adjacency lists are usually more efficient.

**Dense graph:**
- Has many edges.
- Adjacency matrices can be useful.

## 5. Python Graph Implementation

Example of an undirected graph:

```python
data_centers = {
    "Frankfurt": ["Berlin", "Paris"],
    "Berlin": ["Frankfurt", "Amsterdam"],
    "Paris": ["Frankfurt", "Amsterdam"],
    "Amsterdam": ["Berlin", "Paris"]
}
```

Checking whether two vertices are directly connected:

```python
if "Berlin" in data_centers["Frankfurt"]:
    print("Connected")
```

Adding an undirected edge:

```python
data_centers["Frankfurt"].append("Amsterdam")
data_centers["Amsterdam"].append("Frankfurt")
```

Removing an undirected edge:

```python
data_centers["Frankfurt"].remove("Amsterdam")
data_centers["Amsterdam"].remove("Frankfurt")
```

For a directed graph, only one direction needs to be added or removed.

## 6. Key Takeaways

- Graphs represent relationships and connections.
- Vertices represent objects; edges represent connections.
- Directed graphs represent one-way relationships.
- Undirected graphs represent mutual relationships.
- Weighted graphs assign numerical values to edges.
- Adjacency lists are generally suitable for sparse graphs.
- Adjacency matrices are useful when fast edge lookups are important.

---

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

---

# Day 10 — Shortest Paths and Dijkstra's Algorithm

## 1. Shortest Path

A shortest path is the path between two vertices with the lowest total cost.

In a weighted graph, the cost is the sum of the weights of the edges along the path.

Example:

```text
          5
     A -------- B
     |          |
   2 |          | 2
     |          |
     C -------- D
          3
```

Two possible paths from A to D:

- A → B → D = 5 + 2 = 7
- A → C → D = 2 + 3 = 5

The shortest path is:

`A → C → D`

Total cost: `5`

## 2. Dijkstra's Algorithm

Dijkstra's algorithm finds the shortest paths from a starting vertex to other vertices in a weighted graph with **non-negative edge weights**.

### Main Concepts

**Distance dictionary**

Stores the currently known shortest distance from the starting vertex to every other vertex.

Initially:
- Start vertex: `0`
- All other vertices: infinity (`float("inf")`)

**Previous dictionary**

Stores the previous vertex on the currently known shortest path.

It is used to reconstruct the final path.

**Visited set**

Stores vertices whose shortest distance has been finalized.

**Relaxation**

Relaxation means checking whether a newly discovered path is shorter than the currently known path.

```python
new_distance = distances[current] + weight

if new_distance < distances[neighbor]:
    distances[neighbor] = new_distance
    previous[neighbor] = current
```

If the new path is shorter, update the distance and previous vertex.

## 3. Dijkstra's Algorithm Steps

1. Initialize all distances to infinity.
2. Set the starting vertex distance to zero.
3. Select the unvisited vertex with the smallest known distance.
4. Examine its neighbors.
5. Calculate possible new distances.
6. Update distances when a shorter path is found.
7. Mark the current vertex as visited.
8. Repeat until the destination is reached or no reachable vertices remain.
9. Reconstruct the shortest path using the `previous` dictionary.

## 4. Python Implementation

The original implementation uses `min()` to select the unvisited vertex with the smallest distance.

File: `dijkstra.py`

```python
def dijkstra(graph, start, end):
    previous = {}
    distances = {}
    visited = set()
    path = []

    for vertex in graph:
        distances[vertex] = float("inf")

    distances[start] = 0

    while len(visited) < len(distances):

        current = min(
            (vertex for vertex in distances if vertex not in visited),
            key=distances.get
        )

        if distances[current] == float("inf"):
            break

        if current == end:
            break

        visited.add(current)

        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                new_distance = distances[current] + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current

    if distances[end] == float("inf"):
        return None

    current = end

    while current is not None:
        path.append(current)
        current = previous.get(current)

    path.reverse()

    return path
```

Example weighted graph:

```python
graph = {
    "A": {"B": 5, "C": 2},
    "B": {"A": 5, "D": 2},
    "C": {"A": 2, "D": 3},
    "D": {"B": 2, "C": 3}
}

print(dijkstra(graph, "A", "D"))
```

Output:

```text
['A', 'C', 'D']
```

## 5. Important Limitations

Dijkstra's algorithm requires non-negative edge weights.

Negative edge weights can cause incorrect results because a vertex's distance may be improved after it has already been finalized.

**Bellman-Ford** is an alternative algorithm that supports negative edge weights, provided there is no reachable negative-weight cycle.

## 6. Complexity

For the implementation using `min()`:

- Time: `O(V² + E)`, commonly simplified to `O(V²)`.
- Space: `O(V)`.

The repeated linear search for the smallest unvisited distance is the main performance limitation.

## 7. BFS vs Dijkstra

| Feature | BFS | Dijkstra |
|---|---|---|
| Graph type | Unweighted | Weighted |
| Edge weights | Not considered | Non-negative |
| Goal | Fewest edges | Lowest total cost |
| Data structure | Queue | Priority queue |
| Shortest path | Unweighted graphs | Non-negative weighted graphs |

---

# Day 11 — Priority Queues, Heaps, and Optimized Dijkstra

## 1. Priority Queue

A priority queue is a data structure in which elements are processed according to their priority rather than insertion order.

- Regular queue: FIFO (First In, First Out).
- Priority queue: Highest-priority element is processed first.
- In Dijkstra's algorithm, the smallest known distance has the highest priority.

## 2. Min-Heap

A min-heap is a complete binary tree where every parent is smaller than or equal to its children.

Key properties:
- The smallest element is always at the root.
- A heap is not fully sorted.
- Insertion and removal maintain the heap property.

| Operation | Time Complexity |
|---|---:|
| Peek smallest | O(1) |
| Insert | O(log n) |
| Remove smallest | O(log n) |

### Heap Operations

**Insertion (sift up):**
1. Insert the new element at the next available position.
2. Compare it with its parent.
3. Swap while the heap property is violated.

**Removal (sift down):**
1. Remove the root.
2. Move the last element to the root.
3. Compare it with its children.
4. Swap with the smaller child until the heap property is restored.

## 3. Python heapq

Python provides the `heapq` module for min-heap operations.

```python
import heapq

numbers = [7, 3, 9, 2, 5]

heapq.heapify(numbers)
heapq.heappush(numbers, 4)

smallest = heapq.heappop(numbers)
```

Important operations:

| Operation | Purpose |
|---|---|
| `heapify()` | Converts a list into a heap |
| `heappush()` | Inserts an element |
| `heappop()` | Removes and returns the smallest element |

Repeatedly calling `heappop()` retrieves elements in ascending order.

Note: The heap itself is not sorted.

## 4. Priority Queue with Tuples

For Dijkstra's algorithm, we store pairs:

```python
(distance, vertex)
```

Example:

```python
priority_queue = [
    (0, "A"),
    (5, "B"),
    (2, "C"),
    (7, "D")
]

heapq.heapify(priority_queue)
```

Python compares tuples by their first element first. Therefore, the smallest distance receives the highest priority.

## 5. Optimizing Dijkstra's Algorithm

The original implementation selects the next vertex using:

```python
current = min(
    (vertex for vertex in distances if vertex not in visited),
    key=distances.get
)
```

This requires scanning the unvisited vertices repeatedly.

Its time complexity is:

`O(V² + E)`

The optimized implementation uses a min-heap:

```python
priority_queue = [(0, start)]
heapq.heapify(priority_queue)
```

The algorithm retrieves the next vertex efficiently:

```python
distance, current = heapq.heappop(priority_queue)
```

When a shorter path is discovered, it updates the distance and inserts a new entry:

```python
distances[neighbor] = new_distance
previous[neighbor] = current

heapq.heappush(
    priority_queue,
    (new_distance, neighbor)
)
```

## 6. Stale Queue Entries

When a shorter path to a vertex is discovered, the priority queue may still contain its previous, longer distance.

Instead of searching the heap to update the old entry, we insert the improved distance.

When an outdated entry is eventually removed, we skip it:

```python
if distance > distances[current]:
    continue
```

This prevents processing an outdated distance.

## 7. Optimized Dijkstra Complexity

| Implementation | Time Complexity |
|---|---:|
| Original Dijkstra (linear search) | O(V² + E) |
| Optimized Dijkstra (min-heap) | O((V + E) log V) |

For a connected graph, the optimized complexity is commonly expressed as:

`O(E log V)`

The heap-based implementation is particularly useful for large, sparse graphs.

## 8. Important Concepts

- A priority queue processes elements according to priority.
- A min-heap provides efficient access to the smallest element.
- Python's `heapq` implements a min-heap.
- Dijkstra uses `(distance, vertex)` tuples in its priority queue.
- Stale entries are skipped when their distance is worse than the current best-known distance.
- Dijkstra requires non-negative edge weights.
- The heap-based implementation is generally more efficient than repeatedly scanning all unvisited vertices.

## 9. Practical Implementations

- `graph_basics.py` — Basic graph representation and operations.
- `graph_bfs.py` — Breadth-First Search implementation.
- `graph_dfs.py` — Depth-First Search implementation.
- `dijkstra.py` — Original and optimized Dijkstra implementations.
- `priority_queue.py` — Experiments with Python's `heapq` module.

---

## Summary: Days 8–11

| Day | Topic | Key Learning |
|---|---|---|
| 8 | Introduction to Graphs | Vertices, edges, graph types, representations |
| 9 | Graph Traversal | BFS, DFS, queues, stacks, visited sets |
| 10 | Shortest Paths | Dijkstra's algorithm and relaxation |
| 11 | Priority Queues and Heaps | Min-heaps, `heapq`, optimized Dijkstra |

**Days 8–11 completed.**