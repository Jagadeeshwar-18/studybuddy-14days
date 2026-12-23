import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.3,
    max_tokens: int | None = None,
):
    chosen = (provider or os.getenv("LLM_PROVIDER", "groq")).strip().lower()
    if chosen == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=model or os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature,
        )
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("Missing GROQ_API_KEY in .env")
    resolved_model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    return ChatGroq(model=resolved_model, temperature=temperature, max_tokens=max_tokens)
