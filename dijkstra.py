import heapq

def dijkstra(graph, start):
    distances, _ = dijkstra_with_paths(graph, start)
    return distances


def dijkstra_with_paths(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    pq = [(0, start)]

    while pq:
        distance, node = heapq.heappop(pq)

        if distance > distances[node]:
            continue

        for neighbor, weight in graph[node].items():
            new_distance = distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = node
                heapq.heappush(pq, (new_distance, neighbor))

    paths = {}

    for target in graph:
        path = []
        current = target

        while current is not None:
            path.append(current)
            current = previous[current]

        paths[target] = list(reversed(path)) if distances[target] != float("inf") else []

    return distances, paths
