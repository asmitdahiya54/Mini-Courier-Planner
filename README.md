# 🚚 CourierPro – Intelligent Mini Courier Planner

A Python Flask-based courier planning system developed as a Design and Analysis of Algorithms (DAA) capstone project at **K.R. Mangalam University**.

CourierPro demonstrates how algorithmic techniques can improve parcel prioritisation, delivery planning, shortest-path calculation, and route optimisation.

## ✨ Features

- **Dashboard:** Overview of parcels, delivery locations, and planning results.
- **Parcel Management:** Add and delete parcels.
- **Merge Sort:** Sort parcels by priority.
- **0/1 Knapsack:** Select parcels within a given capacity.
- **Dijkstra's Algorithm:** Calculate shortest distances between locations.
- **Nearest Neighbor TSP:** Generate a delivery route visiting selected locations.
- **Algorithm Center:** View algorithm explanations, execution traces, and complexity.
- **Benchmark Lab:** Run performance tests and generate reports and charts.

## 🧠 Algorithms Used

| Algorithm | Purpose | Time Complexity |
|---|---|---|
| Merge Sort | Sort parcels by priority | O(n log n) |
| 0/1 Knapsack | Select parcels within capacity | O(nW) |
| Dijkstra's Algorithm | Find shortest paths | O((V + E) log V) |
| Nearest Neighbor TSP | Generate a delivery route | O(V²) |

*Note: Nearest Neighbor is a heuristic and does not guarantee the optimal TSP route.*

## 🛠️ Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON
- Matplotlib (for benchmark charts, where supported)

## 📁 Project Structure

```text
Mini-Courier-Planner/
│
├── dashboard.py
├── sorting.py
├── knapsack.py
├── dijkstra.py
├── tsp.py
├── graph.py
├── benchmark.py
├── performance.py
│
├── data/
│   ├── parcels.json
│   └── locations.json
│
├── templates/
│   ├── index.html
│   ├── algorithms.html
│   ├── tsp.html
│   └── benchmark.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── results/
    ├── performance.csv
    ├── performance_report.csv
    ├── correctness_report.csv
    ├── runtime.png
    ├── sorting_knapsack.png
    └── graph_performance.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Mini-Courier-Planner
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the virtual environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Flask

```bash
py -m pip install flask
```

Install any additional dependencies required by your project.

### 6. Run the application

```bash
py dashboard.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📊 Benchmarking

The project includes a benchmarking module to compare algorithm execution times across different input sizes.

The benchmark module:
- Measures execution time over multiple trials.
- Tests sorting and knapsack with different parcel counts.
- Tests graph algorithms with different graph sizes.
- Checks algorithm correctness.
- Generates CSV reports and performance charts.

## 🎓 Academic Information

**Project:** Mini-Courier-Planner  
**Application Name:** CourierPro – Intelligent Logistics  
**Subject:** Design and Analysis of Algorithms  
**Course Code:** ETCCDA302  
**University:** K.R. Mangalam University  
**Department:** School of Engineering and Technology (SOET)  
**Programme:** B.Tech CSE – Cybersecurity  
**Semester:** 3  
**Academic Session:** 2026–2027  

### Developed By

**Asmit**  
Roll Number: 2501410016

### Faculty Guide

**Vishwanil Suman**

## 🚀 Future Improvements

- Integration with real-world maps and GPS.
- More advanced vehicle-routing algorithms.
- Database integration.
- User authentication and role management.
- Live delivery tracking.
- Improved route optimisation for larger delivery networks.

## 📜 License

This project was developed for academic and educational purposes.