let chart;
let map;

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

    map = L.map("map").setView(coordinates.Depot, 14);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: "OpenStreetMap"
    }).addTo(map);
}

async function runPlanner() {
    const button = document.querySelector("header button");
    button.disabled = true;
    button.innerText = "Optimizing...";

    try {
        const response = await fetch("/api/run");
        if (!response.ok) throw new Error("Optimization failed");

        const data = await response.json();

        document.getElementById("total").innerText = data.parcels.length;
        document.getElementById("selected").innerText = data.selected.length;
        document.getElementById("distance").innerText = data.distance + " km";

        document.getElementById("parcelTable").innerHTML =
            data.sorted.map(p => `
            <tr>
                <td>${p.id}</td>
                <td>${p.destination}</td>
                <td>${p.weight} kg</td>
                <td>${p.priority}</td>
                <td>${p.deadline}</td>
                <td><button onclick="deleteParcel('${p.id}')">Delete</button></td>
            </tr>`).join("");

        document.getElementById("packingInfo").innerHTML =
            `Total Weight: <b>${data.total_weight} kg</b> |
             Capacity: <b>20 kg</b> |
             Priority Value: <b>${data.priority_value}</b>`;

        document.getElementById("selectedList").innerHTML =
            data.selected.map(p =>
                `<span class="route-node">${p.id}</span>`
            ).join("");

        document.getElementById("routeDisplay").innerText =
            "Delivery Sequence: " + data.route.join(" ? ");

        document.getElementById("routeDistance").innerText =
            "Total Distance: " + data.distance + " km";

        initializeMap();

        map.eachLayer(layer => {
            if (layer instanceof L.Marker || layer instanceof L.Polyline) {
                map.removeLayer(layer);
            }
        });

        Object.entries(coordinates).forEach(([name, position]) => {
            L.marker(position).addTo(map).bindPopup(name);
        });

        const routeCoordinates = data.route.map(x => coordinates[x]);

        L.polyline(routeCoordinates, {
            color: "#315eea",
            weight: 5
        }).addTo(map);

        map.fitBounds(routeCoordinates, {padding: [30, 30]});

        if (chart) chart.destroy();

        chart = new Chart(document.getElementById("performanceChart"), {
            type: "bar",
            data: {
                labels: data.performance.map(x => x.name),
                datasets: [{
                    label: "Execution Time (seconds)",
                    data: data.performance.map(x => x.time)
                }]
            },
            options: {responsive: true}
        });

    } catch(error) {
        alert(error.message);
    }

    button.disabled = false;
    button.innerText = "Run Optimization";
}

document.getElementById("parcelForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const parcel = {
        id: document.getElementById("pid").value.trim(),
        destination: document.getElementById("destination").value,
        weight: document.getElementById("weight").value,
        priority: document.getElementById("priority").value,
        deadline: document.getElementById("deadline").value
    };

    const response = await fetch("/api/add", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(parcel)
    });

    const result = await response.json();
    document.getElementById("message").innerText =
        result.message || result.error;

    if(response.ok) {
        this.reset();
        runPlanner();
    }
});

async function deleteParcel(id) {
    if(!confirm("Delete parcel " + id + "?")) return;

    const response = await fetch("/api/delete/" + encodeURIComponent(id), {
        method: "DELETE"
    });

    const result = await response.json();
    alert(result.message || result.error);

    if(response.ok) runPlanner();
}

window.addEventListener("DOMContentLoaded", runPlanner);
