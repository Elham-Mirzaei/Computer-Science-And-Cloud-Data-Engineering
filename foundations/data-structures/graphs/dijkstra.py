def dijkstra(graph, start, end):
    previous = {}
    distances = {}
    visited = set()
    path = []
    for vertex in graph:
        distances[vertex] = float("inf")
    distances[start] = 0

    while len(visited) < len(distances):

        current = min((vertex for vertex in distances if vertex not in visited),
                      key=distances.get)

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

    while current is not None:
        path.append(current)
        current = previous.get(current)

    path.reverse()
    return path




graph = {
    "A": {"B": 5, "C": 2},
    "B": {"A": 5, "D": 2},
    "C": {"A": 2, "D": 3},
    "D": {"B": 2, "C": 3}
}

graph1 = {
    "A": {"B": 5},
    "B": {"A": 5},
    "C": {"D": 3},
    "D": {"C": 3}
}

print(dijkstra(graph, "A", "D"))
print(dijkstra(graph1, "A", "D"))