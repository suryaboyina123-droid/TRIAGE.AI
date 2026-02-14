const form = document.getElementById("triageForm");
const resultSection = document.getElementById("resultSection");

form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const formData = new FormData(form);

    const response = await fetch("/predict", {
        method: "POST",
        body: formData
    });

    const result = await response.json();

    document.getElementById("riskLevel").innerText = result.Risk_Level;
    document.getElementById("department").innerText = result.Department;
    document.getElementById("confidence").innerText = result.Confidence + "%";

    resultSection.classList.remove("hidden");

    createChart(result.Confidence);
});

function createChart(confidence) {
    const ctx = document.getElementById("confidenceChart");

    new Chart(ctx, {
        type: "doughnut",
        data: {
            labels: ["Confidence", "Remaining"],
            datasets: [{
                data: [confidence, 100 - confidence],
                backgroundColor: ["#00ffcc", "#333"]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: false }
            }
        }
    });
}
