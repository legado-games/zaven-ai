
const API_URL = "https://SEU-SERVIDOR-PYTHON.com";

const messages = document.getElementById("messages");
const input = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const welcome = document.getElementById("welcome");

const sessionId = crypto.randomUUID();

function addMessage(text, type) {
  const message = document.createElement("div");

  message.className = `message ${type}`;
  message.textContent = text;

  messages.appendChild(message);
  message.scrollIntoView({ behavior: "smooth" });
}

async function sendMessage() {
  const text = input.value.trim();

  if (!text) return;

  if (welcome) {
    welcome.style.display = "none";
  }

  addMessage(text, "user");

  input.value = "";
  sendButton.disabled = true;

  const loading = document.createElement("div");
  loading.className = "message assistant";
  loading.textContent = "ZAVEN AI está pensando...";
  messages.appendChild(loading);

  try {
    const response = await fetch(`${API_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        message: text,
        session_id: sessionId
      })
    });

    if (!response.ok) {
      throw new Error("Erro ao consultar o servidor.");
    }

    const data = await response.json();

    loading.textContent =
      data.response || "Não consegui gerar uma resposta.";
  } catch (error) {
    loading.textContent =
      "Não foi possível conectar à ZAVEN AI. O servidor Python ainda precisa ser publicado.";
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

sendButton.addEventListener("click", sendMessage);

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    sendMessage();
  }
});

document.querySelectorAll(".suggestion").forEach((button) => {
  button.addEventListener("click", () => {
    input.value = button.textContent.trim();
    sendMessage();
  });
});
