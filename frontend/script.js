const chat = document.getElementById("chat-box");
const input = document.getElementById("question");

// Escape user input (prevents broken HTML)
function escapeHTML(str) {
    return str
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;");
}

async function sendMessage() {

    const question = input.value.trim();
    if (question === "") return;

    // Show user message safely
    chat.innerHTML += `
        <div class="message user">
            ${escapeHTML(question)}
        </div>
    `;

    input.value = "";

    // Call backend
    const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            question: question
        })
    });

    const data = await response.json();

    // Show AI message with Markdown rendering
    chat.innerHTML += `
        <div class="message ai">
            ${marked.parse(data.response)}
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;
}

input.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});