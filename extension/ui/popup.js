fetch("http://127.0.0.1:8000/health")
  .then((r) => r.json())
  .then(() => {
    const el = document.getElementById("status");
    el.textContent = "🟢 Backend Connected (localhost:8000)";
    el.style.color = "#4ade80";
  })
  .catch(() => {
    const el = document.getElementById("status");
    el.textContent = "🔴 Backend Offline (Run uvicorn)";
    el.style.color = "#f87171";
  });
