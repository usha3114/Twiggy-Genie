const API_URL = "https://twiggy-genie-api-yd3r.onrender.com";

let conversationId = localStorage.getItem("twiggyConversationId");

if (!conversationId) {
conversationId = crypto.randomUUID();
localStorage.setItem("twiggyConversationId", conversationId);
}

async function sendMessage() {
const input = document.getElementById("userInput");
const message = input.value.trim();

if (!message) return;

addMessage(message, "user-message");
input.value = "";

const sendButton = document.querySelector(".chat-input button");
sendButton.disabled = true;

const loading = addMessage(
    "Twiggy Genie is thinking...",
    "bot-message"
);

try {
    const response = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message,
            conversation_id: conversationId
        })
    });

    if (!response.ok) {
        throw new Error(`Backend error: ${response.status}`);
    }

    const data = await response.json();

    loading.textContent = data.reply || "No response received.";

} catch (error) {
    loading.textContent =
        "Unable to connect. Please check whether the backend server is running.";

    console.error("Twiggy Genie Error:", error);

} finally {
    sendButton.disabled = false;
    input.focus();
}

}

function addMessage(message, className) {
const chatMessages = document.getElementById("chatMessages");

const messageElement = document.createElement("div");
messageElement.className = className;
messageElement.textContent = message;

chatMessages.appendChild(messageElement);
chatMessages.scrollTop = chatMessages.scrollHeight;

return messageElement;

}

function quickMessage(message) {
document.getElementById("userInput").value = message;
sendMessage();
}

document.getElementById("userInput").addEventListener(
"keydown",
function(event) {
if (event.key === "Enter") {
sendMessage();
}
}
);