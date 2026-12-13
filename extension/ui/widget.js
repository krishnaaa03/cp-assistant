(function () {
  if (document.getElementById("cp-ai-toggle")) return;

  const API_BASE = "https://cp-assistant-e00h.onrender.com";

  const toggleBtn = document.createElement("button");
  toggleBtn.id = "cp-ai-toggle";
  toggleBtn.textContent = "⚡ CP Assistant";

  const panel = document.createElement("div");
  panel.id = "cp-ai-panel";
  panel.innerHTML = `
    <div id="cp-ai-header">
      <div>
        <h3>CP Assistant</h3>
        <div id="cp-ai-meta">Ready • Hint Lv 0 • Mem 0/15</div>
      </div>
      <div>
        <button id="cp-ai-reset">Reset</button>
        <button id="cp-ai-close">✕</button>
      </div>
    </div>
    <div id="cp-ai-quick">
      <button class="cp-chip" data-q="Give me a progressive hint for this problem.">💡 Hint</button>
      <button class="cp-chip" data-q="Explain this problem statement and constraints simply.">📖 Explain</button>
      <button class="cp-chip" data-q="Debug my current code and find edge cases.">🐛 Debug</button>
      <button class="cp-chip" data-q="How can I optimize my time and space complexity?">🚀 Optimize</button>
    </div>
    <div id="cp-ai-messages">
      <div class="cp-msg assistant">Hey! I can read this problem automatically. Ask for a progressive hint, explanation, or help debugging your code.</div>
    </div>
    <div id="cp-ai-input-area">
      <input id="cp-ai-input" type="text" placeholder="Ask about this problem..." />
      <button id="cp-ai-send">Send</button>
    </div>
  `;

  document.body.appendChild(toggleBtn);
  document.body.appendChild(panel);

  const messagesEl = panel.querySelector("#cp-ai-messages");
  const inputEl = panel.querySelector("#cp-ai-input");
  const metaEl = panel.querySelector("#cp-ai-meta");

  toggleBtn.addEventListener("click", () => {
    panel.style.display = panel.style.display === "flex" ? "none" : "flex";
  });

  panel.querySelector("#cp-ai-close").addEventListener("click", () => {
    panel.style.display = "none";
  });

  panel.querySelector("#cp-ai-reset").addEventListener("click", async () => {
    const sessionId = window.CPExtractor.getSessionId();
    await fetch(`${API_BASE}/reset/${sessionId}`, { method: "POST" }).catch(() => {});
    messagesEl.innerHTML = `<div class="cp-msg assistant">Session reset! Fresh 15-message memory & Hint Level 0.</div>`;
    metaEl.textContent = "Ready • Hint Lv 0 • Mem 0/15";
  });

  function appendMessage(role, text, badge = "") {
    const div = document.createElement("div");
    div.className = `cp-msg ${role}`;
    if (badge) {
      const b = document.createElement("div");
      b.className = "cp-badge";
      b.textContent = badge;
      div.appendChild(b);
    }
    const content = document.createElement("div");
    content.textContent = text;
    div.appendChild(content);
    messagesEl.appendChild(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return div;
  }

  async function sendMessage(text) {
    if (!text.trim()) return;
    appendMessage("user", text);
    inputEl.value = "";

    const loadingEl = appendMessage("assistant", "Thinking...");
    const problem = window.CPExtractor.extractProblem();
    const sessionId = window.CPExtractor.getSessionId();

    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          session_id: sessionId,
          message: text,
          problem,
        }),
      });
      const data = await res.json();
      loadingEl.remove();

      if (!res.ok) {
        appendMessage("assistant", `Error: ${data.detail || "Backend error"}`);
        return;
      }

      const badge = `Agent: ${data.intent}${data.intent === "hint" ? ` (Lv ${data.hint_level})` : ""}`;
      appendMessage("assistant", data.reply, badge);
      metaEl.textContent = `${problem.platform} • Hint Lv ${data.hint_level} • Mem ${data.memory_count}/15`;
    } catch (err) {
      loadingEl.remove();
      appendMessage("assistant", "Could not connect to FastAPI backend at https://cp-assistant-e00h.onrender.com. Make sure uvicorn is running!");
    }
  }

  panel.querySelector("#cp-ai-send").addEventListener("click", () => sendMessage(inputEl.value));
  inputEl.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage(inputEl.value);
  });

  panel.querySelectorAll(".cp-chip").forEach((chip) => {
    chip.addEventListener("click", () => sendMessage(chip.dataset.q));
  });
})();
