
async function detectSpam() {
    const emailInput = document.getElementById("emailInput");
    const detectBtn = document.getElementById("detectBtn");
    const errorMessage = document.getElementById("errorMessage");
    const resultCard = document.getElementById("resultCard");

    const email = emailInput.value.trim();

    errorMessage.textContent = "";

    if (!email) {
        errorMessage.textContent = "Please enter an email message.";
        return;
    }

    detectBtn.disabled = true;
    detectBtn.textContent = "Analyzing...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed.");
        }

        // Display prediction
        const status = document.getElementById("resultStatus");

        status.textContent = data.prediction;
        status.className = "result-status " +
            (data.prediction === "SPAM" ? "spam" : "ham");

        // Display confidence
        document.getElementById("confidenceValue").textContent =
            data.confidence + "%";

        document.getElementById("confidenceBar").style.width =
            data.confidence + "%";

        // Display probabilities
        document.getElementById("spamValue").textContent =
            data.spam_probability + "%";

        document.getElementById("hamValue").textContent =
            data.ham_probability + "%";

        document.getElementById("resultNote").textContent =
            data.prediction === "SPAM"
            ? "Warning: This email may contain spam content."
            : "This email was classified as legitimate.";

        resultCard.classList.remove("hidden");

        resultCard.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    } catch (error) {
        errorMessage.textContent = error.message;
    } finally {
        detectBtn.disabled = false;
        detectBtn.textContent = "Detect Spam";
    }
}

function clearForm() {
    document.getElementById("emailInput").value = "";
    document.getElementById("errorMessage").textContent = "";
    document.getElementById("resultCard").classList.add("hidden");
    document.getElementById("confidenceBar").style.width = "0%";
}
