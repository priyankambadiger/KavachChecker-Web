
const analyzeBtn = document.getElementById("analyzeBtn");
const messageInput = document.getElementById("messageInput");
const resultDiv = document.getElementById("result");

analyzeBtn.addEventListener("click", async function () {
    const message = messageInput.value.trim();

    if (!message) {
        resultDiv.textContent = "Please enter a message first.";
        return;
    }

    resultDiv.textContent = "Analyzing message...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        if (!response.ok) {
            resultDiv.textContent = data.error || "Something went wrong.";
            return;
        }

        resultDiv.innerHTML = `
            <h2>${data.verdict}</h2>

            <h1>Risk Score: ${data.score}/100</h1>

            <progress value="${data.score}" max="100"></progress>

            <p>${data.explanation}</p>

            <h3>Warning Signs</h3>
            <p>${data.warning_signs.length
                ? data.warning_signs.join(", ")
                : "No known warning signs found."}</p>

            <h3>Detected Categories</h3>
            <p>${data.categories.join(", ") || "None"}</p>

            <h3>Safety Recommendation</h3>
            <p>${data.recommendation}</p>
        `;

    } catch (error) {
        resultDiv.textContent = "Unable to analyze. Please try again.";
        console.error(error);
    }
});
