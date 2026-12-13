from typing import TypedDict
from langgraph.graph import StateGraph, END
from server.core.schemas import ProblemContext
from server.core.memory import memory_manager
from server.agents.router import classify_intent
from server.agents.specialists import (
    hint_agent,
    debug_agent,
    explain_agent,
    solver_agent,
    optimize_agent,
    general_agent,
)


class AgentState(TypedDict):
    session_id: str
    message: str
    problem: ProblemContext
    history: str
    intent: str
    hint_level: int
    reply: str


async def router_node(state: AgentState) -> dict:
    has_code = bool(state["problem"].user_code.strip())
    intent = await classify_intent(state["message"], state["history"], has_code)

    if intent == "hint":
        hint_level = memory_manager.increment_hint_level(state["session_id"])
    else:
        hint_level = memory_manager.get_hint_level(state["session_id"])

    return {"intent": intent, "hint_level": hint_level}


async def hint_node(state: AgentState) -> dict:
    return {"reply": await hint_agent(state)}


async def debug_node(state: AgentState) -> dict:
    return {"reply": await debug_agent(state)}


async def explain_node(state: AgentState) -> dict:
    return {"reply": await explain_agent(state)}


async def solve_node(state: AgentState) -> dict:
    return {"reply": await solver_agent(state)}


async def optimize_node(state: AgentState) -> dict:
    return {"reply": await optimize_agent(state)}


async def general_node(state: AgentState) -> dict:
    return {"reply": await general_agent(state)}


def route_to_agent(state: AgentState) -> str:
    return state["intent"]


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router", router_node)
    graph.add_node("hint", hint_node)
    graph.add_node("debug", debug_node)
    graph.add_node("explain", explain_node)
    graph.add_node("solve", solve_node)
    graph.add_node("optimize", optimize_node)
    graph.add_node("general", general_node)

    graph.set_entry_point("router")
    graph.add_conditional_edges(
        "router",
        route_to_agent,
        {
            "hint": "hint",
            "debug": "debug",
            "explain": "explain",
            "solve": "solve",
            "optimize": "optimize",
            "general": "general",
        },
    )

    for node in ["hint", "debug", "explain", "solve", "optimize", "general"]:
        graph.add_edge(node, END)

    return graph.compile()


cp_graph = build_graph()
