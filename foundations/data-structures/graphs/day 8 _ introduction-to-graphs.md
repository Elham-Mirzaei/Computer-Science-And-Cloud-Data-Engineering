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
