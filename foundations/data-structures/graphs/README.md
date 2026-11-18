## Day 10 – Shortest Paths and Dijkstra's Algorithm

### 1. What is Dijkstra's Algorithm?

Dijkstra's algorithm finds the shortest (lowest-cost) path between a starting vertex and other vertices in a weighted graph.

It works with **non-negative edge weights**.

### 2. Key Concepts

- **Weighted graph:** A graph where edges have numerical costs.
- **Distance:** The currently known lowest cost from the start vertex.
- **Infinity:** Represents a vertex whose distance is not yet known.
- **Relaxation:** Updating a distance when a cheaper path is discovered.
- **Visited set:** Tracks vertices whose shortest distances have been finalized.
- **Previous dictionary:** Stores the predecessor of each vertex to reconstruct the shortest path.

### 3. How the Algorithm Works

1. Set the starting vertex's distance to `0`.
2. Set all other distances to infinity.
3. Select the unvisited vertex with the smallest known distance.
4. Examine its neighbours.
5. Calculate possible new distances.
6. Update distances if a cheaper path is found.
7. Repeat until the destination is reached or no reachable vertices remain.
8. Reconstruct the shortest path using the `previous` dictionary.

### 4. Example

For the following routes:

- A → B → D: cost = 5 + 2 = 7
- A → C → D: cost = 2 + 3 = 5

The shortest path is:

`A → C → D`

Total cost: `5`

### 5. Python Implementation

Implementation: `dijkstra.py`

The function returns the shortest path as a list of vertices. It returns `None` if the destination is unreachable.

### 6. Complexity

For our implementation using a linear scan to select the next vertex:

- **Time:** O(V² + E), approximately O(V²).
- **Space:** O(V).

A priority queue can improve the time complexity to O((V + E) log V).

### 7. BFS vs. Dijkstra

| Algorithm | Purpose |
|---|---|
| BFS | Finds the path with the fewest edges in an unweighted graph. |
| Dijkstra | Finds the lowest-cost path in a weighted graph with non-negative weights. |

### Key Takeaway

BFS optimizes the number of edges. Dijkstra optimizes the total path cost.