document.addEventListener("DOMContentLoaded", function () {
    const tareasCanvas = document.getElementById("tareasChart");
    const evaluacionesCanvas = document.getElementById("evaluacionesChart");
    const materiasCanvas = document.getElementById("materiasChart");

    // -----------------------
    // TAREAS
    // -----------------------
    if (tareasCanvas) {
        const tareasPendientes = parseInt(tareasCanvas.dataset.pendientes) || 0;
        const tareasCompletadas = parseInt(tareasCanvas.dataset.completadas) || 0;

        new Chart(tareasCanvas, {
            type: "doughnut",
            data: {
                labels: ["Pendientes", "Completadas"],
                datasets: [{
                    data: [tareasPendientes, tareasCompletadas],
                    backgroundColor: ["#ffffff", "#5E4B7E"],
                    borderWidth: 0
                }]
            },
            options: {
                cutout: "70%",
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            color: "#fff",
                            usePointStyle: true,
                            pointStyle: "circle"
                        }
                    }
                }
            }
        });
    }

    // -----------------------
    // EVALUACIONES
    // -----------------------
    if (evaluacionesCanvas) {
        const evaluacionesPendientes = parseInt(evaluacionesCanvas.dataset.pendientes) || 0;
        const evaluacionesCompletadas = parseInt(evaluacionesCanvas.dataset.completadas) || 0;

        new Chart(evaluacionesCanvas, {
            type: "doughnut",
            data: {
                labels: ["Pendientes", "Completadas"],
                datasets: [{
                    data: [evaluacionesPendientes, evaluacionesCompletadas],
                    backgroundColor: ["#ffffff", "#5E4B7E"],
                    borderWidth: 0
                }]
            },
            options: {
                cutout: "70%",
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            color: "#fff",
                            usePointStyle: true,
                            pointStyle: "circle"
                        }
                    }
                }
            }
        });
    }

    // -----------------------
    // PROMEDIO POR MATERIA
    // -----------------------
    if (materiasCanvas) {
        const labels = JSON.parse(materiasCanvas.dataset.labels || "[]");
        const promedios = JSON.parse(materiasCanvas.dataset.promedios || "[]");

        new Chart(materiasCanvas, {
            type: "bar",
            data: {
                labels: labels,
                datasets: [{
                    label: "Promedio",
                    data: promedios,
                    backgroundColor: "#EAEAEA",
                    borderRadius: 6,
                    maxBarThickness: 60
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: {
                            color: "#fff"
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        ticks: {
                            color: "#fff"
                        },
                        grid: {
                            color: "#3b3b3b"
                        }
                    },
                    x: {
                        ticks: {
                            color: "#fff"
                        },
                        grid: {
                            color: "#2a2a2a"
                        }
                    }
                }
            }
        });
    }
});