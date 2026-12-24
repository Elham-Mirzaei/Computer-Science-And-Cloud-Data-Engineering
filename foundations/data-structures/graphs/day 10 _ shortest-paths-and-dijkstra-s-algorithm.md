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
