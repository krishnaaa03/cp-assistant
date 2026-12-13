<div align="center">

# ⚡ CP Assistant – Multi-Agent Competitive Programming AI

**Built by [Krishna Puri Goswami](https://github.com/krishnaaa03)**

[![Live Demo](https://img.shields.io/badge/Live%20Playground-Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://cp-assistant-e00h.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Async-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-1C3C3C?style=for-the-badge)](https://langchain-ai.github.io/langgraph/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-LLM-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![Manifest V3](https://img.shields.io/badge/Extension-Manifest%20V3-FF7139?style=for-the-badge&logo=googlechrome&logoColor=white)](https://developer.chrome.com/docs/extensions/mv3/intro/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](./LICENSE)

*Real-time, context-aware Competitive Programming mentor that lives directly inside **LeetCode**, **Codeforces**, and **CodeChef** — powered by a 6-agent LangGraph architecture and progressive hint engine.*

</div>

---

## 🧠 System Architecture & Multi-Agent Workflow

```mermaid
flowchart TD
    A["Browser Extension<br/>LeetCode / Codeforces / CodeChef"] -->|"Extracts Title, Statement & Code"| B["FastAPI Async Backend<br/>POST /chat"]
    B --> C[("Session Memory Manager<br/>15-Msg Sliding Window + Hint Level")]
    C --> D{"LangGraph Intent Router<br/>Structured Output Classifier"}

    D -->|"hint"| E1["Hint Agent<br/>Progressive Lv 1 to Lv 4"]
    D -->|"debug"| E2["Debug Agent<br/>Bug + Counterexample"]
    D -->|"explain"| E3["Explain Agent<br/>Constraints & Breakdown"]
    D -->|"solve"| E4["Solver Agent<br/>Optimal Code + Complexity"]
    D -->|"optimize"| E5["Optimize Agent<br/>TLE/MLE Bottlenecks"]
    D -->|"general"| E6["General Agent<br/>DSA / CP Q&A"]

    E1 & E2 & E3 & E4 & E5 & E6 --> F["Google Gemini LLM"]
    F --> G["Structured Response + Updated Memory"]
    G --> A
```

---

## 🔄 Progressive Hint Engine (Request Lifecycle)

```mermaid
sequenceDiagram
    actor User
    participant Ext as Browser Extension
    participant API as FastAPI Server
    participant Mem as 15-Msg Memory
    participant Graph as LangGraph (6 Agents)

    User->>Ext: Clicks "💡 Hint" on LeetCode/CF/CC
    Ext->>API: POST /chat (problem context + user code + query)
    API->>Mem: Fetch last 15 messages & current hint level
    API->>Graph: Invoke StateGraph(AgentState)
    Graph->>Graph: Classify Intent → "hint" (Increment Level 1→4)
    Graph-->>API: Adaptive Hint (No full code spoiler)
    API->>Mem: Save user query + assistant reply
    API-->>Ext: JSON {reply, intent, hint_level, memory_count}
    Ext-->>User: Renders badge "AGENT: HINT (LV X)"
```

---

## ✨ Core Highlights

| Feature | Implementation |
| :--- | :--- |
| **Multi-Agent Routing** | LangGraph `StateGraph` with Pydantic structured-output intent classification routing across **6 specialized agents**. |
| **Progressive Hint System** | 4-stage ladder: **Lv 1** (Intuition) → **Lv 2** (Data Structure/Pattern) → **Lv 3** (Step-by-Step Logic) → **Lv 4** (Pseudocode). |
| **15-Message Contextual Memory** | Thread-safe per-problem `deque(maxlen=15)` memory so responses adapt to what you've already tried. |
| **Cross-Platform Extension** | Manifest V3 extension auto-extracting problem context on **LeetCode**, **Codeforces**, and **CodeChef** (Chrome & Firefox compatible). |
| **Async FastAPI Backend** | Non-blocking `async/await` endpoints (`/chat`, `/health`, `/reset/{session_id}`) with CORS support for concurrent requests. |

---

## 📁 Project Structure

```text
cp-assistant/
├── server/
│   ├── agents/
│   │   ├── router.py           # Structured-output intent classifier
│   │   └── specialists.py      # 6 specialized Gemini agents
│   ├── core/
│   │   ├── config.py           # Environment & Gemini LLM loader
│   │   ├── memory.py           # 15-message memory + hint level tracker
│   │   └── schemas.py          # Pydantic request/response models
│   ├── graph/
│   │   └── workflow.py         # LangGraph StateGraph & conditional edges
│   ├── main.py                 # FastAPI async application
│   └── requirements.txt
├── extension/
│   ├── extractors/
│   │   └── platform_extractor.js  # DOM scrapers for LC, CF, CC
│   ├── ui/
│   │   ├── widget.js / widget.css # Floating in-page AI chat widget
│   │   └── popup.html / popup.js  # Extension status popup
│   └── manifest.json              # Manifest V3 config
├── .env.example
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & Setup Backend
```bash
git clone [https://github.com/krishnaaa03/cp-assistant.git](https://github.com/krishnaaa03/cp-assistant.git)
cd cp-assistant

python3 -m venv venv
source venv/bin/activate        # Windows: .\venv\Scripts\activate
pip install -r server/requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Add your GEMINI_API_KEY inside .env
```

### 3. Run FastAPI Server
```bash
uvicorn server.main:app --reload --port 8000
```

### 4. Load the Browser Extension
- **Chrome / Brave / Edge:** Open `chrome://extensions` → Enable **Developer mode** → **Load unpacked** → select the `extension/` folder.
- **Firefox:** Open `about:debugging#/runtime/this-firefox` → **Load Temporary Add-on...** → select `extension/manifest.json`.

---

## 👨‍💻 Author

**Krishna Puri Goswami**  
Designed, architected, and built from scratch.  
Licensed under the [MIT License](./LICENSE) © 2026 Krishna Puri Goswami.