
const API_URL = "http://127.0.0.1:8000";

const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("sendButton");
const newChat = document.getElementById("newChat");

let sessionId = crypto.randomUUID();

function addMessage(role, content) {
    const message = document.createElement("div");
    message.className = `message ${role}`;

    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.textContent = role === "user" ? "U" : "Z";

    const text = document.createElement("div");
    text.className = "message-content";
    text.textContent = content;

    message.appendChild(avatar);
    message.appendChild(text);

    messages.appendChild(message);

    message.scrollIntoView({
        behavior: "smooth",
        block: "end"
    });
}

async function sendMessage(message) {
    if (!message.trim()) return;

    welcome.style.display = "none";

    addMessage("user", message);

    input.value = "";
    sendButton.disabled = true;

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });

        if (!response.ok) {
            throw new Error("Erro no servidor.");
        }

        const data = await response.json();

        addMessage("assistant", data.response);

    } catch (error) {
        addMessage(
            "assistant",
            "Não consegui conectar ao servidor ZAVEN. Verifique se o backend está funcionando."
        );

        console.error(error);

    } finally {
        sendButton.disabled = false;
        input.focus();
    }
}

form.addEventListener("submit", function(event) {
    event.preventDefault();
    sendMessage(input.value);
});

newChat.addEventListener("click", function() {
    sessionId = crypto.randomUUID();
    messages.replaceChildren();
    welcome.style.display = "block";
});

document.querySelectorAll("[data-prompt]").forEach(button => {
    button.addEventListener("click", () => {
        sendMessage(button.dataset.prompt);
    });
});
