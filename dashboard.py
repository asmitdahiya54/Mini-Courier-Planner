from flask import Flask, render_template, jsonify, request
from sorting import merge_sort_trace
from tsp import nearest_neighbor_trace
from knapsack import knapsack_details
from dijkstra import dijkstra_with_paths
import json
import time
import os

from sorting import merge_sort
from knapsack import knapsack
from graph import calculate_all_distances
from tsp import nearest_neighbor
from performance import save_performance
from benchmark import run_benchmarks

app = Flask(__name__)

PARCEL_FILE = "data/parcels.json"
GRAPH_FILE = "data/locations.json"

def read_json(path):
    with open(path) as f:
        return json.load(f)

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/run")
def run_project():

    parcels = read_json(PARCEL_FILE)
    graph = read_json(GRAPH_FILE)

    performance = []

    start = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    performance.append(["Merge Sort", time.perf_counter()-start])

    start = time.perf_counter()
    selected, value = knapsack(sorted_parcels, 20)
    performance.append(["Knapsack", time.perf_counter()-start])

    start = time.perf_counter()
    distances = calculate_all_distances(graph)
    performance.append(["Dijkstra", time.perf_counter()-start])

    destinations = list(dict.fromkeys(
        p["destination"] for p in selected
    ))

    start = time.perf_counter()
    route, distance = nearest_neighbor(
        distances, destinations
    )
    performance.append(["Nearest Neighbor TSP",
                        time.perf_counter()-start])

    save_performance(performance)

    return jsonify({
        "parcels": parcels,
        "sorted": sorted_parcels,
        "selected": selected,
        "priority_value": value,
        "total_weight": sum(p["weight"] for p in selected),
        "capacity": 20,
        "route": route,
        "distance": distance,
        "distances": distances,
        "performance": [
            {"name": p[0], "time": p[1]}
            for p in performance
        ]
    })

@app.route("/api/add", methods=["POST"])
def add_parcel():

    data = request.get_json()
    parcels = read_json(PARCEL_FILE)

    required = ["id", "destination", "weight", "priority", "deadline"]

    if not data or not all(k in data for k in required):
        return jsonify({"error": "All fields are required"}), 400

    if any(p["id"] == data["id"] for p in parcels):
        return jsonify({"error": "Parcel ID already exists"}), 400

    if data["destination"] not in read_json(GRAPH_FILE):
        return jsonify({"error": "Invalid destination"}), 400

    try:
        data["weight"] = int(data["weight"])
        data["priority"] = int(data["priority"])

        if data["weight"] <= 0 or not 1 <= data["priority"] <= 10:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Weight must be positive and priority 1-10"}), 400

    data["id"] = str(data["id"]).strip()
    data["destination"] = str(data["destination"]).strip()
    data["deadline"] = str(data["deadline"]).strip()

    if not data["id"] or not data["deadline"]:
        return jsonify({"error": "ID and deadline cannot be empty"}), 400

    parcels.append(data)
    save_json(PARCEL_FILE, parcels)

    return jsonify({"message": "Parcel added successfully"})

@app.route("/api/delete/<parcel_id>", methods=["DELETE"])
def delete_parcel(parcel_id):

    parcels = read_json(PARCEL_FILE)
    updated = [p for p in parcels if p["id"] != parcel_id]

    if len(updated) == len(parcels):
        return jsonify({"error": "Parcel not found"}), 404

    save_json(PARCEL_FILE, updated)

    return jsonify({"message": "Parcel deleted successfully"})

@app.route("/algorithms")
def algorithms_page():
    return render_template("algorithms.html")


@app.route("/api/algorithm-details")
def algorithm_details():

    parcels = read_json(PARCEL_FILE)
    graph = read_json(GRAPH_FILE)

    # Merge Sort visualization
    sorted_parcels, sorting_steps = merge_sort_trace(parcels)

    # Knapsack DP visualization
    selected, value, dp_table = knapsack_details(
        sorted_parcels, 20
    )

    # Dijkstra shortest paths from depot
    source = "Depot" if "Depot" in graph else next(iter(graph))

    distances, paths = dijkstra_with_paths(graph, source)

    return jsonify({
        "sorting": {
            "sorted": sorted_parcels,
            "steps": sorting_steps
        },
        "knapsack": {
            "table": dp_table,
            "selected": selected,
            "value": value,
            "capacity": 20
        },
        "dijkstra": {
            "source": source,
            "distances": distances,
            "paths": paths
        }
    })
    
@app.route("/tsp")
def tsp_page():
    return render_template("tsp.html")


@app.route("/api/tsp-details")
def tsp_details():

    parcels = read_json(PARCEL_FILE)
    graph = read_json(GRAPH_FILE)

    selected, value = knapsack(
        merge_sort(parcels), 20
    )

    distances = calculate_all_distances(graph)

    locations = list(dict.fromkeys(
        p["destination"] for p in selected
    ))

    route, distance, steps = nearest_neighbor_trace(
        distances, locations
    )

    return jsonify({
        "route": route,
        "distance": distance,
        "steps": steps,
        "locations": locations,
        "priority_value": value
    })    

@app.route("/benchmark")
def benchmark_page():
    return render_template("benchmark.html")


@app.route("/api/benchmark/run", methods=["POST"])
def benchmark_api():
    try:
        result = run_benchmarks(trials=3)
        return jsonify(result)
    except Exception as error:
        return jsonify({"error": str(error)}), 500

if __name__ == "__main__":
    app.run(debug=True)

