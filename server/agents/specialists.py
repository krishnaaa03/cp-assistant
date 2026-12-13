from langchain_core.prompts import ChatPromptTemplate
from server.core.config import get_llm

HINT_LEVEL_GUIDES = {
    1: "LEVEL 1 (Nudge): Give only a high-level observation or intuition. Do NOT name the exact algorithm or give code.",
    2: "LEVEL 2 (Direction): Suggest the relevant data structure or algorithmic pattern (e.g., two pointers, DP, binary search). Still NO code.",
    3: "LEVEL 3 (Approach): Outline the step-by-step logic and key state transitions/invariants. NO full code.",
    4: "LEVEL 4 (Pseudocode): Provide clear pseudocode and edge cases to watch out for, without writing the final copy-paste solution.",
}


async def _run_agent(system_prompt: str, state: dict, temperature: float = 0.3) -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        (
            "human",
            "Platform: {platform}\n"
            "Problem: {title}\n"
            "Statement:\n{description}\n\n"
            "User's Current Code ({language}):\n```\n{user_code}\n```\n\n"
            "Recent Conversation (last 15 msgs):\n{history}\n\n"
            "User Query: {message}"
        ),
    ])
    llm = get_llm(temperature=temperature)
    chain = prompt | llm
    response = await chain.ainvoke({
        "platform": state["problem"].platform,
        "title": state["problem"].title,
        "description": state["problem"].description[:4000],
        "language": state["problem"].language,
        "user_code": state["problem"].user_code or "None provided",
        "history": state["history"],
        "message": state["message"],
    })
    if isinstance(response.content, list):
        return "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in response.content
        )
    return str(response.content)


async def hint_agent(state: dict) -> str:
    level = state.get("hint_level", 1)
    guide = HINT_LEVEL_GUIDES.get(level, HINT_LEVEL_GUIDES[4])
    system_prompt = (
        "You are a Competitive Programming Mentor giving progressive hints. "
        f"{guide} "
        "Adapt your hint to what the user has already tried in the conversation history. Keep it concise."
    )
    return await _run_agent(system_prompt, state)


async def debug_agent(state: dict) -> str:
    system_prompt = (
        "You are an expert Competitive Programming Debugger. "
        "Analyze the user's code against the problem constraints. "
        "Identify the exact bug (logic error, off-by-one, integer overflow, TLE, or edge case), "
        "give a small counterexample test case that breaks it, and show the minimal fix."
    )
    return await _run_agent(system_prompt, state, temperature=0.2)


async def explain_agent(state: dict) -> str:
    system_prompt = (
        "You are a Competitive Programming Tutor. "
        "Break down the problem statement into simple terms: input/output, constraints, "
        "what the constraints imply about target time complexity, and walk through one sample case."
    )
    return await _run_agent(system_prompt, state)


async def solver_agent(state: dict) -> str:
    system_prompt = (
        "You are a Grandmaster Competitive Programmer. "
        "Provide the optimal approach, briefly explain why it works, state Time & Space complexity, "
        "and write clean, well-commented code in the user's preferred language."
    )
    return await _run_agent(system_prompt, state, temperature=0.2)


async def optimize_agent(state: dict) -> str:
    system_prompt = (
        "You are an Algorithms & Complexity Specialist. "
        "Analyze the Time and Space complexity of the user's current approach, "
        "identify the bottleneck causing TLE/MLE, and explain how to optimize it to pass the constraints."
    )
    return await _run_agent(system_prompt, state, temperature=0.2)


async def general_agent(state: dict) -> str:
    system_prompt = (
        "You are a helpful Competitive Programming Assistant. "
        "Answer the user's DSA/CP question clearly and concisely with examples where helpful."
    )
    return await _run_agent(system_prompt, state)
