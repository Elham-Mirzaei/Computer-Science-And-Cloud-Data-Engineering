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
