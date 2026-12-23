import os
import time
from dotenv import load_dotenv
from studybuddy.llm import get_llm

load_dotenv()

prompts = [
    "Explain an AI agent vs a chatbot in one sentence.",
    "Give 3 bullet points on why RAG reduces hallucinations.",
    "Write a 2-line Python docstring for a function that chunks text.",
]

candidates = [
    ("groq-large", "groq", os.getenv("GROQ_LARGE_MODEL", "openai/gpt-oss-120b")),
    ("groq-small", "groq", os.getenv("GROQ_SMALL_MODEL", "openai/gpt-oss-20b")),
    ("ollama-local", "ollama", os.getenv("OLLAMA_MODEL", "llama3.2")),
]

print("| Model | Prompt # | Latency (s) | Preview |")
print("| --- | --- | ---: | --- |")

for label, provider, model_name in candidates:
    for idx, prompt in enumerate(prompts, start=1):
        try:
            llm = get_llm(provider=provider, model=model_name, temperature=0.2)
            t0 = time.perf_counter()
            resp = llm.invoke(prompt)
            elapsed = time.perf_counter() - t0
            text = " ".join(str(resp.content).split())
            preview = (text[:85] + "...") if len(text) > 85 else text
            print(f"| {label} (`{model_name}`) | P{idx} | {elapsed:.2f} | {preview} |")
        except Exception as exc:
            err = " ".join(str(exc).split())[:75]
            print(f"| {label} (`{model_name}`) | P{idx} | err | {err} |")
