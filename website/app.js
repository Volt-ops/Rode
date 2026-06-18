const fileInput = document.getElementById('fileInput');

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (e) => {
        const data = JSON.parse(e.target.result);
        displayDashboard(data);
    };
    reader.readAsText(file);
});

function displayDashboard(data) {
    // Show sections
    document.getElementById('cards').style.display = 'grid';
    document.getElementById('charts').style.display = 'grid';
    document.getElementById('tableSection').style.display = 'block';

    // Fill cards
    document.getElementById('totalRecords').textContent = data.total_records;
    document.getElementById('normalCount').textContent = data.normal_count;
    document.getElementById('threatCount').textContent = data.threat_count;
    document.getElementById('scanTime').textContent = data.scan_time;

    // Pie chart
    new Chart(document.getElementById('pieChart'), {
        type: 'doughnut',
        data: {
            labels: ['Normal', 'Threats'],
            datasets: [{
                data: [data.normal_count, data.threat_count],
                backgroundColor: ['#34d399', '#f87171'],
                borderWidth: 0
            }]
        },
        options: {
            plugins: { legend: { labels: { color: '#e0e0e0' } } }
        }
    });

    // Bar chart
    const labels = data.threats.map((t, i) => `Threat ${i + 1}`);
    const bytes = data.threats.map(t => t.bytes_sent);
    new Chart(document.getElementById('barChart'), {
        type: 'bar',
        data: {
            labels,
            datasets: [{
                label: 'Bytes Sent',
                data: bytes,
                backgroundColor: '#f87171',
                borderRadius: 6
            }]
        },
        options: {
            plugins: { legend: { labels: { color: '#e0e0e0' } } },
            scales: {
                x: { ticks: { color: '#9ca3af' }, grid: { color: '#1f2937' } },
                y: { ticks: { color: '#9ca3af' }, grid: { color: '#1f2937' } }
            }
        }
    });

    // Threats table
    const tbody = document.getElementById('threatTable');
    tbody.innerHTML = '';
    data.threats.forEach(t => {
        tbody.innerHTML += `
            <tr>
                <td>${t.timestamp}</td>
                <td>${t.src_ip}</td>
                <td>${t.dst_ip}</td>
                <td>${t.protocol}</td>
                <td>${t.bytes_sent.toLocaleString()}</td>
                <td>${t.duration}s</td>
                <td><span class="badge">⚠️ THREAT</span></td>
            </tr>
        `;
    });
}