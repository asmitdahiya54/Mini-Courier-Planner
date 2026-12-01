def load_graph(data):
    return data

def calculate_all_distances(graph):
    from dijkstra import dijkstra

    result = {}

    for location in graph:
        result[location] = dijkstra(graph, location)

    return result
