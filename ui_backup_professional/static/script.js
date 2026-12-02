let chart = null;
let map = null;
let currentData = null;
let allParcels = [];

const coordinates = {
    Depot: [28.4595, 77.0266],
    A: [28.4650, 77.0350],
    B: [28.4500, 77.0400],
    C: [28.4450, 77.0200],
    D: [28.4700, 77.0150],
    E: [28.4550, 77.0100]
};

function initializeMap() {
    if (map) return;

    map = L.map("map").setView(coordinates.Depot, 13);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: "&copy; OpenStreetMap contributors",
        maxZoom: 19
    }).addTo(map);
}

function renderMap(route) {
    initializeMap();

    map.eachLayer(layer => {
        if (layer instanceof L.Marker || layer instanceof L.Polyline) {
            map.removeLayer(layer);
        }
    });

    Object.entries(coordinates).forEach(([name, position]) => {
        const isDepot = name === "Depot";

        L.circleMarker(position, {
            radius: isDepot ? 10 : 8,
            color: isDepot ? "#159b72" : "#3867e8",
            fillColor: isDepot ? "#20c997" : "#5d85f5",
            fillOpacity: 1,
            weight: 3
        }).addTo(map).bindPopup(
            "<b>" + (isDepot ? "Main Depot" : "Delivery Location " + name) + "</b>"
        );
    });

    const points = route.map(location => coordinates[location]).filter(Boolean);

    if (points.length > 1) {
        L.polyline(points, {
            color: "#3867e8",
            weight: 5,
            opacity: .9
        }).addTo(map);

        map.fitBounds(points, {padding: [35, 35]});
    } else {
        map.setView(coordinates.Depot, 13);
    }

    setTimeout(() => map.invalidateSize(), 200);
}

function renderParcels(parcels) {
    allParcels = parcels;

    const table = document.getElementById("parcelTable");

    if (!parcels.length) {
        table.innerHTML = '<tr><td colspan="6">No parcels registered.</td></tr>';
        return;
    }

    table.innerHTML = parcels.map(p => `
        <tr>
            <td>${escapeHTML(p.id)}</td>
            <td>Location ${escapeHTML(p.destination)}</td>
            <td>${p.weight} kg</td>
            <td><span class="priority-pill">${p.priority} / 10</span></td>
            <td>${escapeHTML(p.deadline)}</td>
            <td>
                <button class="delete-btn"
                    onclick="deleteParcel('${encodeURIComponent(p.id)}')">
                    Delete
                </button>
            </td>
        </tr>
    `).join("");
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, c => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[c]);
}

function filterParcels() {
    const query = document.getElementById("searchParcel").value.toLowerCase();

    const filtered = allParcels.filter(p =>
        p.id.toLowerCase().includes(query) ||
        p.destination.toLowerCase().includes(query)
    );

    renderParcels(filtered);
}

function renderPacking(data) {
    document.getElementById("packingWeight").innerText =
        data.total_weight + " kg";

    document.getElementById("packingValue").innerText =
        data.priority_value;

    const percentage = Math.min(
        100,
        data.total_weight / data.capacity * 100
    );

    document.getElementById("capacityProgress").style.width =
        percentage + "%";

    document.getElementById("capacityText").innerText =
        percentage.toFixed(0) + "% capacity used";

    document.getElementById("selectedList").innerHTML =
        data.selected.length
        ? data.selected.map(p =>
            `<span class="selected-chip">${escapeHTML(p.id)}</span>`
          ).join("")
        : "No parcels selected.";
}

function renderChart(performance) {
    const canvas = document.getElementById("performanceChart");

    if (chart) chart.destroy();

    chart = new Chart(canvas, {
        type: "bar",
        data: {
            labels: performance.map(x => x.name),
            datasets: [{
                label: "Execution time (seconds)",
                data: performance.map(x => x.time),
                backgroundColor: [
                    "#4775ed",
                    "#16a477",
                    "#9270dd",
                    "#e69b48"
                ],
                borderRadius: 7,
                maxBarThickness: 55
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {display: false},
                tooltip: {
                    callbacks: {
                        label: item => item.raw.toFixed(8) + " seconds"
                    }
                }
            },
            scales: {
                x: {
                    grid: {display: false},
                    ticks: {font: {family: "Inter", size: 10}}
                },
                y: {
                    beginAtZero: true,
                    grid: {color: "#edf0f5"},
                    ticks: {font: {family: "Inter", size: 10}}
                }
            }
        }
    });
}

async function runPlanner() {
    const button = document.querySelector(".top-actions .primary-btn");

    button.disabled = true;
    button.innerText = "Optimizing...";

    try {
        const response = await fetch("/api/run");

        if (!response.ok) throw new Error("Could not run optimization.");

        const data = await response.json();
        currentData = data;

        document.getElementById("total").innerText = data.parcels.length;
        document.getElementById("selected").innerText = data.selected.length;
        document.getElementById("distance").innerHTML =
            data.distance + ' <span class="unit">km</span>';

        renderParcels(data.sorted);
        renderPacking(data);

        const routeText = data.route.join(" → ");

        document.getElementById("routeDisplay").innerText = routeText;
        document.getElementById("routeDistance").innerText =
            data.distance + " km";

        renderMap(data.route);
        renderChart(data.performance);

    } catch(error) {
        alert(error.message);
    } finally {
        button.disabled = false;
        button.innerText = "↻ Run Optimization";
    }
}

document.getElementById("parcelForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const message = document.getElementById("message");

    const parcel = {
        id: document.getElementById("pid").value.trim(),
        destination: document.getElementById("destination").value,
        weight: document.getElementById("weight").value,
        priority: document.getElementById("priority").value,
        deadline: document.getElementById("deadline").value
    };

    try {
        const response = await fetch("/api/add", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(parcel)
        });

        const result = await response.json();

        message.style.color = response.ok ? "#159b72" : "#c54e4e";
        message.innerText = result.message || result.error;

        if (response.ok) {
            this.reset();
            await runPlanner();
        }
    } catch(error) {
        message.style.color = "#c54e4e";
        message.innerText = "Could not connect to the server.";
    }
});

async function deleteParcel(encodedId) {
    const id = decodeURIComponent(encodedId);

    if (!confirm("Are you sure you want to delete " + id + "?")) return;

    try {
        const response = await fetch(
            "/api/delete/" + encodeURIComponent(id),
            {method: "DELETE"}
        );

        const result = await response.json();

        if (!response.ok) throw new Error(result.error || "Delete failed.");

        alert(result.message);
        await runPlanner();

    } catch(error) {
        alert(error.message);
    }
}

document.querySelectorAll(".nav-item").forEach(item => {
    item.addEventListener("click", function() {
        document.querySelectorAll(".nav-item").forEach(x =>
            x.classList.remove("active")
        );
        this.classList.add("active");
    });
});

window.addEventListener("DOMContentLoaded", runPlanner);
