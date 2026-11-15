# Day 8 — Introduction to Graphs

## 1. What Is a Graph?

A graph is a non-linear data structure used to represent relationships and connections between objects.

A graph consists of:

- **Vertices (V):** Nodes representing entities.
- **Edges (E):** Connections between vertices.

A graph is represented mathematically as:

`G = (V, E)`

Examples:
- Computer networks
- Cloud infrastructure
- Social networks
- Transportation networks
- Database relationships

A tree is a special type of graph that is connected and contains no cycles. A tree with V vertices has exactly V − 1 edges.

## 2. Directed vs. Undirected Graphs

### Undirected Graph

Connections work in both directions.

Example:
- Frankfurt ↔ Berlin

Both vertices reference each other in their adjacency lists.

### Directed Graph

Connections have a specific direction.

Example:
- Frankfurt → Berlin

This does not automatically mean Berlin → Frankfurt exists.

## 3. Weighted vs. Unweighted Graphs

### Unweighted Graph

Represents whether a connection exists.

Example:
- Frankfurt is connected to Berlin.

### Weighted Graph

Each edge has a numerical value (weight).

Examples:
- Network latency
- Distance
- Cost
- Bandwidth

Example: Frankfurt → Berlin has a latency of 20 milliseconds.

A graph can independently be directed or undirected, and weighted or unweighted.

## 4. Graph Representation

### Adjacency List

Stores each vertex and its neighbouring vertices.

```python
data_centers = {
    "Frankfurt": ["Berlin", "Paris"],
    "Berlin": ["Frankfurt", "Amsterdam"],
    "Paris": ["Frankfurt", "Amsterdam"],
    "Amsterdam": ["Berlin", "Paris"]
}
```

Space complexity: **O(V + E)**

Checking a connection: **O(degree)**

Best suited for sparse graphs.

### Adjacency Matrix

Uses a two-dimensional matrix to represent connections.

- `1` means a connection exists.
- `0` means no connection exists.

Example:

| | Frankfurt | Berlin | Paris | Amsterdam |
|---|---:|---:|---:|---:|
| Frankfurt | 0 | 1 | 1 | 0 |
| Berlin | 1 | 0 | 0 | 1 |
| Paris | 1 | 0 | 0 | 1 |
| Amsterdam | 0 | 1 | 1 | 0 |

Space complexity: **O(V²)**

Checking a connection: **O(1)**

Best suited for dense graphs.

## 5. Weighted Graph in Python

A dictionary containing nested dictionaries can represent a weighted graph.

```python
data_centers = {
    "Frankfurt": {
        "Berlin": 20,
        "Paris": 15
    },
    "Berlin": {
        "Frankfurt": 20,
        "Amsterdam": 10
    },
    "Paris": {
        "Frankfurt": 15,
        "Amsterdam": 25
    },
    "Amsterdam": {
        "Berlin": 10,
        "Paris": 25
    }
}
```

Retrieve the latency between two cities:

```python
data_centers["Frankfurt"]["Paris"]
```

Output:

```text
15
```

## 6. Graph Operations in Python

### Check a Connection

```python
"Paris" in data_centers["Frankfurt"]
```

### Add an Edge

For an undirected graph, update both adjacency lists:

```python
data_centers["Paris"].append("Berlin")
data_centers["Berlin"].append("Paris")
```

### Remove an Edge

For an undirected graph, remove it from both adjacency lists:

```python
data_centers["Berlin"].remove("Paris")
data_centers["Paris"].remove("Berlin")
```

### Retrieve an Edge Weight

```python
def get_latency(graph, city_a, city_b):
    return graph[city_a][city_b]
```

## 7. Complexity Comparison

| Operation | Adjacency List | Adjacency Matrix |
|---|---|---|
| Space complexity | O(V + E) | O(V²) |
| Check connection | O(degree) | O(1) |
| Iterate over neighbours | O(degree) | O(V) |

Where:

- V = Number of vertices.
- E = Number of edges.
- Degree = Number of neighbours of a vertex.

## 8. Key Takeaways

- Graphs represent relationships between entities.
- Vertices represent entities; edges represent connections.
- Trees are connected, acyclic graphs.
- Directed graphs represent one-way connections.
- Undirected graphs represent two-way connections.
- Weighted graphs assign numerical values to edges.
- Adjacency lists are memory-efficient for sparse graphs.
- Adjacency matrices provide constant-time connection checks.
- Python dictionaries and lists can represent graphs.