
const analyzeBtn = document.getElementById("analyzeBtn");
const messageInput = document.getElementById("messageInput");
const resultDiv = document.getElementById("result");

analyzeBtn.addEventListener("click", async function () {
    const message = messageInput.value.trim();

    if (!message) {
        resultDiv.innerHTML = "Please enter a message first.";
        return;
    }

    resultDiv.innerHTML = "Analyzing message...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        if (!response.ok) {
            resultDiv.textContent = data.error || "Something went wrong.";
            return;
        }

        resultDiv.innerHTML = `
            <h3>${data.verdict}</h3>
            <p>${data.explanation}</p>
            <p><strong>Warning signs:</strong></p>
            <p>${data.warning_signs.length
                ? data.warning_signs.join(", ")
                : "No known warning signs found."}</p>
        `;

    } catch (error) {
        resultDiv.textContent = "Unable to analyze. Please try again.";
        console.error(error);
    }
});
