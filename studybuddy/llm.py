import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(
    model: str | None = None,
    temperature: float = 0.3,
    max_tokens: int | None = None,
):
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("Missing GROQ_API_KEY in .env")
    resolved_model = model or os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    return ChatGroq(model=resolved_model, temperature=temperature, max_tokens=max_tokens)
