<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Corporate Performance Dashboard</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
        body { font-family: 'Inter', sans-serif; background-color: #f8fafc; }
        .chart-container { position: relative; height: 300px; width: 100%; }
        .gradient-growth { background: linear-gradient(135deg, #1e293b 0%, #334155 100%); }
    </style>
</head>
<body class="p-4 md:p-8">

    <!-- Header -->
    <div class="max-w-7xl mx-auto mb-8 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-3xl font-bold text-slate-900">Performance Finanziaria</h1>
            <p class="text-slate-500 text-lg">Analisi comparativa biennale: Strategia di Scalata 2024-2025</p>
        </div>
        <div class="flex gap-2">
            <span class="inline-flex items-center px-4 py-2 bg-emerald-100 text-emerald-700 rounded-full text-sm font-semibold">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path></svg>
                Record Storico Raggiunto
            </span>
        </div>
    </div>

    <!-- KPI Cards -->
    <div class="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <!-- Totale 2024 -->
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <p class="text-slate-500 font-medium mb-1">Ricavi Totali 2024</p>
            <h3 class="text-3xl font-bold text-slate-400">€ 1.250.000</h3>
            <div class="mt-4 flex items-center text-slate-400 text-sm">
                <span>Baseline di riferimento</span>
            </div>
        </div>

        <!-- Totale 2025 -->
        <div class="gradient-growth p-6 rounded-2xl shadow-xl text-white">
            <p class="text-slate-300 font-medium mb-1 text-opacity-80">Ricavi Totali 2025 (Proiezione)</p>
            <h3 class="text-3xl font-bold">€ 4.685.000</h3>
            <div class="mt-4 flex items-center text-emerald-400 text-sm font-bold">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path></svg>
                +274.8% YoY
            </div>
        </div>

        <!-- New Customers -->
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <p class="text-slate-500 font-medium mb-1">Acquisizione Clienti</p>
            <h3 class="text-3xl font-bold text-slate-800">1.842</h3>
            <div class="mt-4 flex items-center text-emerald-600 text-sm font-bold">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path></svg>
                +185% rispetto al 2024
            </div>
        </div>
    </div>

    <!-- Main Charts Section -->
    <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
        <!-- Revenue Chart -->
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h4 class="text-xl font-bold text-slate-800 mb-6">Trend Ricavi Mensili (€)</h4>
            <div class="chart-container">
                <canvas id="revenueChart"></canvas>
            </div>
        </div>

        <!-- Comparative Bar Chart -->
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h4 class="text-xl font-bold text-slate-800 mb-6">Confronto Trimestrale 2024 vs 2025</h4>
            <div class="chart-container">
                <canvas id="comparisonChart"></canvas>
            </div>
        </div>
    </div>

    <!-- Secondary Data -->
    <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Distribution -->
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h4 class="text-lg font-bold text-slate-800 mb-4">Mercati di Espansione 2025</h4>
            <div class="space-y-4">
                <div>
                    <div class="flex justify-between text-sm mb-1">
                        <span>Europa (EMEA)</span>
                        <span class="font-bold">45%</span>
                    </div>
                    <div class="w-full bg-slate-100 h-2 rounded-full">
                        <div class="bg-indigo-600 h-2 rounded-full" style="width: 45%"></div>
                    </div>
                </div>
                <div>
                    <div class="flex justify-between text-sm mb-1">
                        <span>Nord America</span>
                        <span class="font-bold">38%</span>
                    </div>
                    <div class="w-full bg-slate-100 h-2 rounded-full">
                        <div class="bg-indigo-500 h-2 rounded-full" style="width: 38%"></div>
                    </div>
                </div>
                <div>
                    <div class="flex justify-between text-sm mb-1">
                        <span>Asia Pacifico</span>
                        <span class="font-bold">17%</span>
                    </div>
                    <div class="w-full bg-slate-100 h-2 rounded-full">
                        <div class="bg-indigo-400 h-2 rounded-full" style="width: 17%"></div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Table -->
        <div class="lg:col-span-2 bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
            <div class="p-6 border-b border-slate-50">
                <h4 class="text-lg font-bold text-slate-800">Performance Dipartimentale (Top 3)</h4>
            </div>
            <table class="w-full text-left border-collapse">
                <thead class="bg-slate-50 text-slate-500 text-sm uppercase">
                    <tr>
                        <th class="p-4 font-semibold text-center">Dip.</th>
                        <th class="p-4 font-semibold text-center">Fatturato 2024</th>
                        <th class="p-4 font-semibold text-center">Fatturato 2025</th>
                        <th class="p-4 font-semibold text-center">Crescita %</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    <tr>
                        <td class="p-4 font-medium text-slate-700 text-center">SaaS Core</td>
                        <td class="p-4 text-slate-500 text-center">€ 600k</td>
                        <td class="p-4 font-bold text-slate-900 text-center">€ 2.400k</td>
                        <td class="p-4 text-emerald-600 font-bold text-center">+300%</td>
                    </tr>
                    <tr>
                        <td class="p-4 font-medium text-slate-700 text-center">Enterprise Services</td>
                        <td class="p-4 text-slate-500 text-center">€ 450k</td>
                        <td class="p-4 font-bold text-slate-900 text-center">€ 1.550k</td>
                        <td class="p-4 text-emerald-600 font-bold text-center">+244%</td>
                    </tr>
                    <tr>
                        <td class="p-4 font-medium text-slate-700 text-center">Data Analytics</td>
                        <td class="p-4 text-slate-500 text-center">€ 200k</td>
                        <td class="p-4 font-bold text-slate-900 text-center">€ 735k</td>
                        <td class="p-4 text-emerald-600 font-bold text-center">+267%</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>

    <!-- Footer Note -->
    <div class="max-w-7xl mx-auto mt-8 text-center text-slate-400 text-sm italic">
        * Tutti i valori sono espressi in Euro (€). Dati fittizi generati per scopi dimostrativi di crescita scalare.
    </div>

    <script>
        const ctxRevenue = document.getElementById('revenueChart').getContext('2d');
        const ctxComparison = document.getElementById('comparisonChart').getContext('2d');

        // Line Chart: Monthly Trend
        new Chart(ctxRevenue, {
            type: 'line',
            data: {
                labels: ['Gen', 'Feb', 'Mar', 'Apr', 'Mag', 'Giu', 'Lug', 'Ago', 'Set', 'Ott', 'Nov', 'Dic'],
                datasets: [
                    {
                        label: 'Ricavi 2025',
                        data: [210, 245, 290, 320, 350, 410, 450, 480, 520, 580, 630, 0], // Dicembre mancante per simulare anno in corso
                        borderColor: '#4f46e5',
                        backgroundColor: 'rgba(79, 70, 229, 0.1)',
                        fill: true,
                        tension: 0.4,
                        borderWidth: 3,
                        pointBackgroundColor: '#4f46e5'
                    },
                    {
                        label: 'Ricavi 2024',
                        data: [95, 102, 98, 105, 100, 110, 108, 112, 105, 115, 110, 120],
                        borderColor: '#cbd5e1',
                        borderDash: [5, 5],
                        fill: false,
                        tension: 0.2,
                        borderWidth: 2,
                        pointRadius: 0
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { position: 'bottom' } },
                scales: {
                    y: { 
                        beginAtZero: true,
                        grid: { color: '#f1f5f9' },
                        ticks: { callback: value => '€ ' + value + 'k' }
                    },
                    x: { grid: { display: false } }
                }
            }
        });

        // Bar Chart: Quarterly Comparison
        new Chart(ctxComparison, {
            type: 'bar',
            data: {
                labels: ['Q1 (Trim 1)', 'Q2 (Trim 2)', 'Q3 (Trim 3)', 'Q4 (Trim 4)'],
                datasets: [
                    {
                        label: '2024',
                        data: [295, 315, 325, 315],
                        backgroundColor: '#cbd5e1',
                        borderRadius: 6
                    },
                    {
                        label: '2025',
                        data: [745, 1080, 1450, 1410],
                        backgroundColor: '#4f46e5',
                        borderRadius: 6
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { position: 'bottom' } },
                scales: {
                    y: { 
                        beginAtZero: true,
                        grid: { color: '#f1f5f9' },
                        ticks: { callback: value => '€ ' + value + 'k' }
                    },
                    x: { grid: { display: false } }
                }
            }
        });
    </script>
</body>
</html>