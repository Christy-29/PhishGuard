
// ==========================================
// PHISHGUARD - MAIN JAVASCRIPT
// ==========================================

const urlInput = document.getElementById("urlInput");
const scanButton = document.getElementById("scanButton");
const resultBox = document.getElementById("result");
const message = document.getElementById("message");

// ==========================================
// 1. URL SCANNING
// ==========================================

async function scanURL() {
    const url = urlInput.value.trim();

    if (!url) {
        message.textContent = "Please enter a URL.";
        return;
    }

    message.textContent = "Scanning URL...";
    scanButton.disabled = true;

    try {
        const response = await fetch("/api/scan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (!response.ok || !data.valid) {
            message.textContent = data.error || "Unable to scan URL.";
            resultBox.style.display = "none";
            return;
        }

        message.textContent = "";
        displayResults(data);

        await loadDashboard();
        await loadHistory();

    } catch (error) {
        console.error("Scan error:", error);
        message.textContent = "Server connection failed. Please try again.";
    } finally {
        scanButton.disabled = false;
    }
}

// ==========================================
// 2. DISPLAY SCAN RESULTS
// ==========================================

function displayResults(data) {

    if (!resultBox) {
        console.error("Result element not found. Check index.html id='result'.");
        return;
    }

    resultBox.style.display = "block";

    const resultUrl = document.getElementById("resultUrl");
    const riskLevel = document.getElementById("riskLevel");
    const riskScore = document.getElementById("riskScore");
    const riskBar = document.getElementById("riskBar");
    const checksList = document.getElementById("checksList");
    const reasonsList = document.getElementById("reasonsList");

    if (resultUrl) {
        resultUrl.textContent = data.url;
    }

    if (riskLevel) {
        riskLevel.textContent = data.risk_level;
        riskLevel.className = "risk-level " +
            data.risk_level.toLowerCase().replace(" ", "-");
    }

    if (riskScore) {
        riskScore.textContent = data.risk_score + "/100";
    }

    if (riskBar) {
        riskBar.style.width = data.risk_score + "%";
    }

    if (checksList) {
        checksList.innerHTML = "";

        Object.entries(data.checks || {}).forEach(([name, value]) => {
            const li = document.createElement("li");

            let displayValue;

            if (Array.isArray(value)) {
                displayValue = value.length ? value.join(", ") : "None";
            } else if (typeof value === "boolean") {
                displayValue = value ? "Detected / Yes" : "Not detected / No";
            } else {
                displayValue = value;
            }

            li.textContent = name + ": " + displayValue;
            checksList.appendChild(li);
        });
    }

    if (reasonsList) {
        reasonsList.innerHTML = "";

        (data.reasons || []).forEach(reason => {
            const li = document.createElement("li");
            li.textContent = reason;
            reasonsList.appendChild(li);
        });
    }

    resultBox.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}

// ==========================================
// 3. DASHBOARD
// ==========================================

async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard");

        if (!response.ok) {
            throw new Error("Dashboard loading failed");
        }

        const data = await response.json();

        const totalScans = document.getElementById("totalScans");
        const lowRisk = document.getElementById("lowRisk");
        const flagged = document.getElementById("flagged");

        if (totalScans) {
            totalScans.textContent = data.total_scans;
        }

        if (lowRisk) {
            lowRisk.textContent = data.low_risk;
        }

        if (flagged) {
            flagged.textContent = data.flagged;
        }

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}

// ==========================================
// 4. SCAN HISTORY
// ==========================================

async function loadHistory() {
    try {
        const response = await fetch("/api/history");

        if (!response.ok) {
            throw new Error("History loading failed");
        }

        const history = await response.json();

        const historyTable = document.getElementById("historyTable");

        if (!historyTable) return;

        const tbody = historyTable.querySelector("tbody");

        if (!tbody) return;

        tbody.innerHTML = "";

        history.forEach(item => {
            const row = document.createElement("tr");

            const values = [
                item.id,
                item.url,
                item.hostname,
                item.risk_score + "/100",
                item.risk_level,
                item.scan_time
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "";
                row.appendChild(cell);
            });

            tbody.appendChild(row);
        });

        filterHistory();

    } catch (error) {
        console.error("History error:", error);
    }
}

// ==========================================
// 5. HISTORY SEARCH AND FILTER
// ==========================================

function filterHistory() {
    const searchInput = document.getElementById("historySearch");
    const riskFilter = document.getElementById("riskFilter");
    const historyTable = document.getElementById("historyTable");

    if (!historyTable) return;

    const search = searchInput ? searchInput.value.toLowerCase() : "";
    const selectedRisk = riskFilter ? riskFilter.value : "all";

    const rows = historyTable.querySelectorAll("tbody tr");

    rows.forEach(row => {
        const rowText = row.textContent.toLowerCase();
        const riskLevel = row.cells[4]?.textContent.trim();

        const matchesSearch = rowText.includes(search);

        const matchesRisk =
            selectedRisk === "all" ||
            riskLevel === selectedRisk;

        row.style.display =
            matchesSearch && matchesRisk ? "" : "none";
    });
}

// ==========================================
// 6. CSV EXPORT
// ==========================================

async function exportCSV() {
    try {
        const response = await fetch("/api/export");

        if (!response.ok) {
            throw new Error("CSV export failed");
        }

        const blob = await response.blob();
        const downloadURL = URL.createObjectURL(blob);

        const link = document.createElement("a");
        link.href = downloadURL;
        link.download = "PhishGuard_Scan_History.csv";

        document.body.appendChild(link);
        link.click();
        link.remove();

        URL.revokeObjectURL(downloadURL);

    } catch (error) {
        console.error("CSV error:", error);
        alert("Unable to export CSV.");
    }
}

// ==========================================
// 7. PDF REPORT
// ==========================================

async function downloadPDFReport() {

    const url = urlInput ? urlInput.value.trim() : "";

    if (!url) {
        alert("Please scan a URL first.");
        return;
    }

    // Open tab immediately to avoid popup blocking
    const reportTab = window.open("about:blank", "_blank");

    if (!reportTab) {
        alert("Please allow pop-ups for this website.");
        return;
    }

    reportTab.document.write(
        "<html><body style='font-family:Arial;text-align:center;padding:50px;'>" +
        "<h2>Generating PhishGuard Report...</h2>" +
        "<p>Please wait.</p></body></html>"
    );

    try {
        const response = await fetch("/api/report", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        if (!response.ok) {
            throw new Error("PDF generation failed");
        }

        const blob = await response.blob();
        const pdfURL = URL.createObjectURL(blob);

        // Display PDF in the new tab
        reportTab.location.href = pdfURL;

        // Also download PDF
        const link = document.createElement("a");
        link.href = pdfURL;
        link.download = "PhishGuard_Scan_Report.pdf";

        document.body.appendChild(link);
        link.click();
        link.remove();

        setTimeout(() => {
            URL.revokeObjectURL(pdfURL);
        }, 300000);

    } catch (error) {
        console.error("PDF error:", error);

        reportTab.document.body.innerHTML =
            "<h2>Unable to generate PDF report.</h2>" +
            "<p>Please check the Flask server and try again.</p>";
    }
}

// ==========================================
// 8. PAGE INITIALIZATION
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    if (scanButton) {
        scanButton.addEventListener("click", scanURL);
    }

    if (urlInput) {
        urlInput.addEventListener("keypress", event => {
            if (event.key === "Enter") {
                scanURL();
            }
        });
    }

    if (document.getElementById("historySearch")) {
        document.getElementById("historySearch")
            .addEventListener("input", filterHistory);
    }

    if (document.getElementById("riskFilter")) {
        document.getElementById("riskFilter")
            .addEventListener("change", filterHistory);
    }

    loadDashboard();
    loadHistory();
});
