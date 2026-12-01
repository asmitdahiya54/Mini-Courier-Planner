import time
import random
import csv
import os
import matplotlib.pyplot as plt

from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra
from tsp import nearest_neighbor

os.makedirs("results", exist_ok=True)

random.seed(42)

print("\n======================================")
print("     PERFORMANCE TESTING SYSTEM")
print("======================================")

# TEST 1: MERGE SORT AND KNAPSACK

parcel_sizes = [100, 500, 1000, 5000]
sorting_results = []
knapsack_results = []

for size in parcel_sizes:

    parcels = [
        {
            "id": f"P{i}",
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 10)
        }
        for i in range(size)
    ]

    start = time.perf_counter()
    sorted_data = merge_sort(parcels)
    sorting_time = time.perf_counter() - start

    start = time.perf_counter()
    selected, value = knapsack(sorted_data, 20)
    knapsack_time = time.perf_counter() - start

    sorting_results.append((size, sorting_time))
    knapsack_results.append((size, knapsack_time))

    print(f"\nDataset: {size} parcels")
    print(f"Merge Sort: {sorting_time:.6f} seconds")
    print(f"Knapsack: {knapsack_time:.6f} seconds")


# TEST 2: DIJKSTRA AND TSP

graph_sizes = [10, 25, 50, 100]
dijkstra_results = []
tsp_results = []

for size in graph_sizes:

    graph = {str(i): {} for i in range(size)}

    # Create a connected graph
    for i in range(size):
        a = str(i)
        b = str((i + 1) % size)
        weight = random.randint(1, 20)

        graph[a][b] = weight
        graph[b][a] = weight

    # Add additional random connections
    for i in range(size):
        for j in range(i + 2, size):
            if random.random() < 0.05:
                weight = random.randint(1, 20)
                graph[str(i)][str(j)] = weight
                graph[str(j)][str(i)] = weight

    # Dijkstra: all-pairs shortest distances
    start = time.perf_counter()

    distances = {
        node: dijkstra(graph, node)
        for node in graph
    }

    dijkstra_time = time.perf_counter() - start

    # TSP: nearest neighbor
    start = time.perf_counter()

    route, distance = nearest_neighbor(
        distances,
        list(graph.keys()),
        "0"
    )

    tsp_time = time.perf_counter() - start

    dijkstra_results.append((size, dijkstra_time))
    tsp_results.append((size, tsp_time))

    print(f"\nGraph Size: {size} locations")
    print(f"Dijkstra: {dijkstra_time:.6f} seconds")
    print(f"Nearest Neighbor TSP: {tsp_time:.6f} seconds")


# SAVE CSV REPORT

with open("results/performance_report.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Algorithm",
        "Dataset Size",
        "Execution Time (seconds)"
    ])

    for name, results in [
        ("Merge Sort", sorting_results),
        ("Knapsack", knapsack_results),
        ("Dijkstra All-Pairs", dijkstra_results),
        ("Nearest Neighbor TSP", tsp_results)
    ]:

        for size, duration in results:
            writer.writerow([name, size, duration])


# GENERATE PERFORMANCE CHARTS

def create_chart(results, title, filename):

    plt.figure(figsize=(9, 5))

    for name, data in results:
        x = [item[0] for item in data]
        y = [item[1] for item in data]

        plt.plot(x, y, marker="o", label=name)

    plt.xlabel("Input Dataset Size")
    plt.ylabel("Execution Time (seconds)")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/" + filename)
    plt.close()


create_chart(
    [("Merge Sort", sorting_results),
     ("Knapsack", knapsack_results)],
    "Sorting and Dynamic Programming Performance",
    "sorting_knapsack.png"
)

create_chart(
    [("Dijkstra All-Pairs", dijkstra_results),
     ("Nearest Neighbor TSP", tsp_results)],
    "Graph Algorithms Performance",
    "graph_performance.png"
)

print("\n======================================")
print("       TESTING COMPLETED")
print("======================================")

print("\nFiles generated:")
print("1. results/performance_report.csv")
print("2. results/sorting_knapsack.png")
print("3. results/graph_performance.png")

