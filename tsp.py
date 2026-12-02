
def nearest_neighbor(distances, locations, start="Depot"):
    route, total_distance, _ = nearest_neighbor_trace(
        distances, locations, start
    )
    return route, total_distance


def nearest_neighbor_trace(distances, locations, start="Depot"):
    unvisited = set(locations)
    unvisited.discard(start)

    route = [start]
    steps = []
    current = start
    total_distance = 0

    while unvisited:
        candidates = sorted(unvisited)

        comparisons = [
            {
                "location": location,
                "distance": distances[current][location]
            }
            for location in candidates
        ]

        next_location = min(
            candidates,
            key=lambda x: (distances[current][x], x)
        )

        chosen_distance = distances[current][next_location]

        steps.append({
            "current": current,
            "candidates": comparisons,
            "selected": next_location,
            "distance": chosen_distance
        })

        total_distance += chosen_distance
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    return_distance = distances[current][start]
    total_distance += return_distance
    route.append(start)

    steps.append({
        "current": current,
        "candidates": [],
        "selected": start,
        "distance": return_distance,
        "return_to_depot": True
    })

    return route, total_distance, steps
