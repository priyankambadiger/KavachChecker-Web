
// Get the Analyze button
const analyzeBtn = document.getElementById("analyzeBtn");

// Get the message input box
const messageInput = document.getElementById("messageInput");

// Get the result area
const result = document.getElementById("result");

// When user clicks Analyze
analyzeBtn.addEventListener("click", function() {

    // Read the entered message
    const message = messageInput.value.trim();

    // Check whether message is empty
    if (message === "") {

        result.innerHTML =
            "⚠️ Please enter a message first.";

        result.style.color = "red";

    }

    else {

        result.innerHTML =
            "✅ Message received! AI analysis will be connected soon.";

        result.style.color = "green";

    }

});
