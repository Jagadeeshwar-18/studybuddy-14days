from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage, trim_messages
from studybuddy.llm import get_llm

DEFAULT_PERSONA = (
    "You are StudyBuddy, a sharp, encouraging AI study tutor for B.Tech AI & Data Science "
    "and competitive exam prep. Keep answers concise, accurate, and grounded in the chat."
)

def _token_counter(messages: list[BaseMessage]) -> int:
    return sum(max(1, len(str(m.content)) // 4) for m in messages)

def trim_history(
    history: list[BaseMessage],
    max_messages: int = 4,
    max_tokens: int = 1200,
) -> list[BaseMessage]:
    if not history:
        return []
    recent = history[-max_messages:] if max_messages > 0 else []
    return trim_messages(
        recent,
        strategy="last",
        token_counter=_token_counter,
        max_tokens=max_tokens,
        start_on="human",
        include_system=False,
        allow_partial=False,
    )

def chat(
    history: list[BaseMessage],
    user_text: str,
    persona: str = DEFAULT_PERSONA,
    max_messages: int = 4,
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.3,
) -> tuple[str, list[BaseMessage]]:
    llm = get_llm(provider=provider, model=model, temperature=temperature)
    trimmed = trim_history(history, max_messages=max_messages)
    messages: list[BaseMessage] = [
        SystemMessage(content=persona),
        *trimmed,
        HumanMessage(content=user_text),
    ]
    reply = llm.invoke(messages)
    reply_text = str(reply.content)

    updated_history = [
        *history,
        HumanMessage(content=user_text),
        AIMessage(content=reply_text),
    ]
    return reply_text, updated_history
