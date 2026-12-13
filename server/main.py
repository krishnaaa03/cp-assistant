from pathlib import Path
from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from server.core.schemas import ChatRequest, ChatResponse
from server.core.memory import memory_manager
from server.graph.workflow import cp_graph

app = FastAPI(title="CP Assistant API by Krishna Puri Goswami", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/", include_in_schema=False)
async def serve_playground():
    return FileResponse(Path(__file__).parent / "playground.html")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "CP Assistant Multi-Agent Backend"}


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    try:
        history_text = memory_manager.get_formatted_history(req.session_id)

        result = await cp_graph.ainvoke({
            "session_id": req.session_id,
            "message": req.message,
            "problem": req.problem,
            "history": history_text,
            "intent": "",
            "hint_level": memory_manager.get_hint_level(req.session_id),
            "reply": "",
        })

        memory_manager.add_message(req.session_id, "user", req.message)
        memory_manager.add_message(req.session_id, "assistant", result["reply"])

        return ChatResponse(
            reply=result["reply"],
            intent=result["intent"],
            hint_level=result["hint_level"],
            memory_count=len(memory_manager.get_history(req.session_id)),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/reset/{session_id}")
async def reset_session(session_id: str):
    memory_manager.reset_session(session_id)
    return {"status": "reset", "session_id": session_id}
