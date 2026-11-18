import heapq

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


def dijkstra(graph, start, end):
    previous = {}
    distances = {}
    path = []

    for vertex in graph:
        distances[vertex] = float("inf")

    distances[start] = 0
    priority_queue = [(0, start)]
    heapq.heapify(priority_queue)
    while priority_queue:
        distance, current = heapq.heappop(priority_queue)
        if distance > distances[current]:
            continue
        if current == end:
            break
        for neighbor, weight in graph[current].items():
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(priority_queue, (new_distance, neighbor))

    if distances[end] == float("inf"):
        return None
    current = end
    while current is not None:
        path.append(current)
        current = previous.get(current)

    path.reverse()
    return path


graph_test1 = {
    "A": {"B": 4},
    "B": {"A": 4}
}
print(dijkstra(graph_test1, "A", "B"))

graph_test2 = {
    "A": {"B": 8, "C": 3},
    "B": {"A": 8, "D": 2},
    "C": {"A": 3, "B": 2, "D": 7},
    "D": {"B": 2, "C": 7}
}

print(dijkstra(graph_test2, "A", "D"))

graph_test3 = {
    "A": {"B": 2},
    "B": {"A": 2},
    "C": {"D": 5},
    "D": {"C": 5}
}

print(dijkstra(graph_test3, "A", "D"))

print(dijkstra(graph_test1, "A", "A"))

graph_test5 = {
    "A": {"B": 10, "C": 2},
    "B": {"A": 10, "C": 1, "D": 3},
    "C": {"A": 2, "B": 1, "D": 10},
    "D": {"B": 3, "C": 10}
}

print(dijkstra(graph_test5, "A", "D"))