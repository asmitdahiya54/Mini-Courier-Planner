import time
import random
import csv
import os
import statistics

from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra
from tsp import nearest_neighbor

RESULTS_DIR = "results"
os.makedirs(RESULTS_DIR, exist_ok=True)


def average_runtime(function, trials=3):
    timings = []

    for _ in range(trials):
        start = time.perf_counter()
        function()
        timings.append(time.perf_counter() - start)

    return statistics.mean(timings)


def generate_graph(size, seed=42):
    rng = random.Random(seed)
    graph = {str(i): {} for i in range(size)}

    # Ensure graph connectivity with a cycle
    for i in range(size):
        a = str(i)
        b = str((i + 1) % size)
        weight = rng.randint(1, 20)
        graph[a][b] = weight
        graph[b][a] = weight

    # Add random connections
    for i in range(size):
        for j in range(i + 2, size):
            if rng.random() < 0.05:
                weight = rng.randint(1, 20)
                graph[str(i)][str(j)] = weight
                graph[str(j)][str(i)] = weight

    return graph


def run_correctness_tests():
    tests = []

    def record(name, condition, detail):
        tests.append({
            "name": name,
            "status": "PASS" if condition else "FAIL",
            "detail": detail
        })

    # Merge Sort test
    sample = [
        {"id": "A", "priority": 3},
        {"id": "B", "priority": 9},
        {"id": "C", "priority": 5}
    ]

    result = merge_sort(sample)
    record(
        "Merge Sort descending order",
        [p["priority"] for p in result] == [9, 5, 3],
        "Priorities should be sorted from highest to lowest."
    )

    # Knapsack test
    parcels = [
        {"id": "A", "weight": 2, "priority": 10},
        {"id": "B", "weight": 3, "priority": 12},
        {"id": "C", "weight": 4, "priority": 20}
    ]

    selected, value = knapsack(parcels, 5)

    valid = (
        sum(p["weight"] for p in selected) <= 5
        and sum(p["priority"] for p in selected) == value
        and value == 22
    )

    record(
        "0/1 Knapsack optimal selection",
        valid,
        "Capacity 5 should produce maximum priority 22."
    )

    # Dijkstra test
    graph = {
        "A": {"B": 2, "C": 8},
        "B": {"A": 2, "C": 3},
        "C": {"A": 8, "B": 3}
    }

    distances = dijkstra(graph, "A")

    record(
        "Dijkstra shortest distance",
        distances["C"] == 5,
        "Shortest path A -> B -> C should have distance 5."
    )

    # TSP test
    distances = {
        "0": {"0": 0, "1": 2, "2": 4},
        "1": {"0": 2, "1": 0, "2": 3},
        "2": {"0": 4, "1": 3, "2": 0}
    }

    route, distance = nearest_neighbor(
        distances, ["0", "1", "2"], "0"
    )

    valid_route = (
        route[0] == "0"
        and route[-1] == "0"
        and set(route[:-1]) == {"0", "1", "2"}
        and distance == 9
    )

    record(
        "Nearest Neighbor TSP route",
        valid_route,
        "Route must visit every location once and return to start."
    )

    return tests


def run_benchmarks(trials=3):
    random.seed(42)

    parcel_sizes = [100, 500, 1000, 5000]
    graph_sizes = [10, 25, 50, 100]

    rows = []

    # Merge Sort and Knapsack
    for size in parcel_sizes:
        parcels = [
            {
                "id": f"P{i}",
                "weight": random.randint(1, 10),
                "priority": random.randint(1, 10)
            }
            for i in range(size)
        ]

        sorted_data = merge_sort(parcels)

        sorting_time = average_runtime(
            lambda: merge_sort(parcels), trials
        )

        knapsack_time = average_runtime(
            lambda: knapsack(sorted_data, 20), trials
        )

        rows.append({
            "algorithm": "Merge Sort",
            "size": size,
            "average_time": sorting_time,
            "trials": trials
        })

        rows.append({
            "algorithm": "Knapsack",
            "size": size,
            "average_time": knapsack_time,
            "trials": trials
        })

    # Dijkstra and TSP
    for size in graph_sizes:
        graph = generate_graph(size, seed=42 + size)
        nodes = list(graph.keys())

        def calculate_all():
            return {
                node: dijkstra(graph, node)
                for node in nodes
            }

        distances = calculate_all()

        dijkstra_time = average_runtime(calculate_all, trials)

        tsp_time = average_runtime(
            lambda: nearest_neighbor(
                distances, nodes, "0"
            ),
            trials
        )

        rows.append({
            "algorithm": "Dijkstra All-Pairs",
            "size": size,
            "average_time": dijkstra_time,
            "trials": trials
        })

        rows.append({
            "algorithm": "Nearest Neighbor TSP",
            "size": size,
            "average_time": tsp_time,
            "trials": trials
        })

    # CSV report
    csv_path = os.path.join(
        RESULTS_DIR, "performance_report.csv"
    )

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "algorithm",
                "size",
                "average_time",
                "trials"
            ]
        )
        writer.writeheader()
        writer.writerows(rows)

    # Correctness tests
    tests = run_correctness_tests()

    test_path = os.path.join(
        RESULTS_DIR, "correctness_report.csv"
    )

    with open(test_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "status", "detail"]
        )
        writer.writeheader()
        writer.writerows(tests)

    # Charts
    charts = []

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        chart_groups = [
            (
                ["Merge Sort", "Knapsack"],
                "sorting_knapsack.png",
                "Sorting and Knapsack Performance"
            ),
            (
                ["Dijkstra All-Pairs", "Nearest Neighbor TSP"],
                "graph_performance.png",
                "Graph Algorithm Performance"
            )
        ]

        for algorithms, filename, title in chart_groups:
            plt.figure(figsize=(9, 5))

            for algorithm in algorithms:
                data = [
                    row for row in rows
                    if row["algorithm"] == algorithm
                ]

                x = [row["size"] for row in data]
                y = [row["average_time"] for row in data]

                plt.plot(
                    x, y, marker="o", linewidth=2,
                    label=algorithm
                )

            plt.xlabel("Input Size")
            plt.ylabel("Average Execution Time (seconds)")
            plt.title(title)
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig(
                os.path.join(RESULTS_DIR, filename)
            )
            plt.close()

            charts.append(filename)

    except Exception as error:
        print("Chart generation warning:", error)

    return {
        "rows": rows,
        "tests": tests,
        "charts": charts,
        "csv": csv_path,
        "total_tests": len(tests),
        "passed_tests": sum(
            1 for test in tests if test["status"] == "PASS"
        )
    }


if __name__ == "__main__":
    print("Starting CourierPro Benchmark Laboratory...")
    result = run_benchmarks()

    print("\nBENCHMARK RESULTS")

    for row in result["rows"]:
        print(
            f'{row["algorithm"]} | '
            f'Size: {row["size"]} | '
            f'Average: {row["average_time"]:.6f}s'
        )

    print(
        f'\nCorrectness: {result["passed_tests"]}/'
        f'{result["total_tests"]} tests passed'
    )

    print("\nGenerated files:")
    print(result["csv"])

    for chart in result["charts"]:
        print(os.path.join(RESULTS_DIR, chart))
