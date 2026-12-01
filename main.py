import json
import time
from sorting import merge_sort
from knapsack import knapsack
from graph import load_graph, calculate_all_distances
from tsp import nearest_neighbor
from performance import save_performance

def main():

    print("\n======================================")
    print("       MINI COURIER PLANNER")
    print("======================================")

    with open("data/parcels.json") as f:
        parcels = json.load(f)

    with open("data/locations.json") as f:
        graph_data = json.load(f)

    performance = []

    # STEP 1: SORTING
    start = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    performance.append(("Merge Sort", time.perf_counter()-start))

    print("\n1. PARCEL PRIORITIZATION")
    for p in sorted_parcels:
        print(p["id"], "Priority:", p["priority"])

    # STEP 2: KNAPSACK
    start = time.perf_counter()
    selected, value = knapsack(sorted_parcels, 20)
    performance.append(("Knapsack", time.perf_counter()-start))

    print("\n2. OPTIMAL PARCEL SELECTION")
    total_weight = sum(p["weight"] for p in selected)

    for p in selected:
        print(p["id"], "Destination:", p["destination"],
              "Weight:", p["weight"], "kg")

    print("Total Weight:", total_weight, "kg")
    print("Vehicle Capacity: 20 kg")
    print("Total Priority Value:", value)

    # STEP 3: DIJKSTRA
    start = time.perf_counter()
    graph = load_graph(graph_data)
    distances = calculate_all_distances(graph)
    performance.append(("Dijkstra", time.perf_counter()-start))

    print("\n3. SHORTEST PATH DISTANCES")

    for location in distances:
        print(location, ":", distances[location])

    # STEP 4: TSP
    start = time.perf_counter()

    destinations = list(dict.fromkeys(
        p["destination"] for p in selected
    ))

    route, distance = nearest_neighbor(
        distances, destinations
    )

    performance.append(("Nearest Neighbor TSP",
                         time.perf_counter()-start))

    print("\n4. FINAL DELIVERY ROUTE")
    print(" -> ".join(route))
    print("Total Route Distance:", distance, "km")

    # STEP 5: PERFORMANCE
    print("\n5. PERFORMANCE ANALYSIS")

    for name, duration in performance:
        print(name, ":", round(duration, 8), "seconds")

    save_performance(performance)

    print("\n======================================")
    print("       PROJECT COMPLETED")
    print("======================================")

if __name__ == "__main__":
    main()
