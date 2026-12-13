from typing import Literal
from pydantic import BaseModel, Field


class ProblemContext(BaseModel):
    platform: str = "Unknown"
    title: str = "Untitled Problem"
    description: str = ""
    user_code: str = ""
    language: str = "C++"


class ChatRequest(BaseModel):
    session_id: str = Field(..., description="Unique ID per problem/user session")
    message: str = Field(..., min_length=1)
    problem: ProblemContext


class ChatResponse(BaseModel):
    reply: str
    intent: str
    hint_level: int
    memory_count: int


class IntentClassification(BaseModel):
    intent: Literal[
        "hint",
        "debug",
        "explain",
        "solve",
        "optimize",
        "general",
    ] = Field(
        description=(
            "Classify the user's query into one of 6 intents: "
            "'hint' (wants a nudge/clue without full code), "
            "'debug' (code has WA/TLE/RE or a bug), "
            "'explain' (wants problem statement or concept explained), "
            "'solve' (explicitly asks for full solution/code), "
            "'optimize' (asks about time/space complexity or faster approach), "
            "'general' (other CP/DSA follow-up questions)."
        )
    )
    confidence: float = Field(ge=0.0, le=1.0)
