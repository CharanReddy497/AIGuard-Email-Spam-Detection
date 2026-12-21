
let allHistory = [];

// Load prediction history from FastAPI
async function loadHistory() {

    const tableBody = document.getElementById("historyTableBody");
    const errorMessage = document.getElementById("errorMessage");

    tableBody.innerHTML = `
        <tr>
            <td colspan="5" class="empty-message">
                Loading prediction history...
            </td>
        </tr>
    `;

    errorMessage.textContent = "";

    try {

        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("Unable to load prediction history.");
        }

        const data = await response.json();

        allHistory = data.history;

        // Update dashboard statistics
        updateStatistics();

        // Display records
        filterHistory();

    } catch (error) {

        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="empty-message">
                    Failed to load prediction history.
                </td>
            </tr>
        `;

        errorMessage.textContent = error.message;

    }
}


// Update statistics cards
function updateStatistics() {

    const total = allHistory.length;

    const spam = allHistory.filter(
        record => record.prediction === "SPAM"
    ).length;

    const ham = allHistory.filter(
        record => record.prediction === "HAM (LEGITIMATE)"
    ).length;

    document.getElementById("totalEmails").textContent = total;

    document.getElementById("spamEmails").textContent = spam;

    document.getElementById("hamEmails").textContent = ham;
}


// Search and filter history
function filterHistory() {

    const searchText = document.getElementById("searchInput")
        .value.toLowerCase();

    const filterValue = document.getElementById("filterSelect")
        .value;

    let filteredHistory = allHistory.filter(record => {

        const matchesSearch = record.email
            .toLowerCase()
            .includes(searchText);

        const matchesFilter =
            filterValue === "ALL" ||
            (filterValue === "SPAM" && record.prediction === "SPAM") ||
            (filterValue === "HAM" &&
             record.prediction === "HAM (LEGITIMATE)");

        return matchesSearch && matchesFilter;

    });

    displayHistory(filteredHistory);
}


// Display history in table
function displayHistory(records) {

    const tableBody = document.getElementById("historyTableBody");

    const recordCount = document.getElementById("recordCount");

    tableBody.innerHTML = "";

    if (records.length === 0) {

        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="empty-message">
                    No matching records found.
                </td>
            </tr>
        `;

        recordCount.textContent = "Showing 0 records";

        return;
    }

    records.forEach(record => {

        const row = document.createElement("tr");

        const isSpam = record.prediction === "SPAM";

        const statusClass = isSpam ? "spam" : "ham";

        // Format email text safely
        const emailCell = document.createElement("td");
        emailCell.className = "email-cell";
        emailCell.textContent = record.email;

        const idCell = document.createElement("td");
        idCell.textContent = record.id;

        const predictionCell = document.createElement("td");
        const status = document.createElement("span");
        status.className = `status ${statusClass}`;
        status.textContent = record.prediction;
        predictionCell.appendChild(status);

        const confidenceCell = document.createElement("td");
        confidenceCell.className = "confidence";
        confidenceCell.textContent = `${record.confidence}%`;

        const dateCell = document.createElement("td");
        dateCell.textContent = record.created_at;

        row.append(
            idCell,
            emailCell,
            predictionCell,
            confidenceCell,
            dateCell
        );

        tableBody.appendChild(row);

    });

    recordCount.textContent =
        `Showing ${records.length} of ${allHistory.length} records`;
}


// Load history when page opens
document.addEventListener("DOMContentLoaded", loadHistory);
