from langchain_core.prompts import ChatPromptTemplate
from server.core.config import get_llm
from server.core.schemas import IntentClassification

ROUTER_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an intent classifier for a Competitive Programming AI Assistant. "
        "Analyze the user's message and recent conversation context, then classify it "
        "strictly into one of: hint, debug, explain, solve, optimize, general."
    ),
    (
        "human",
        "Recent Chat:\n{history}\n\n"
        "User has written code: {has_code}\n"
        "Current User Message: {message}"
    ),
])


async def classify_intent(message: str, history: str, has_code: bool) -> str:
    llm = get_llm(temperature=0.0).with_structured_output(IntentClassification)
    chain = ROUTER_PROMPT | llm
    result: IntentClassification = await chain.ainvoke({
        "history": history,
        "has_code": "Yes" if has_code else "No",
        "message": message,
    })
    return result.intent
