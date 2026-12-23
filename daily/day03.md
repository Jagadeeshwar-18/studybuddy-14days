# Day 3 — Open and Closed Models: Groq, Ollama and the LangChain Ecosystem

**Date:** Wed 23 Dec 2026  
**Topic:** Open vs. closed models, Groq vs. Ollama, LangChain ecosystem & provider switching  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Learned
- **Open-weight vs. closed models:** Open weights can be self-hosted (Ollama) or served fast via cloud APIs (Groq); closed models are API-only.
- **Groq vs. Ollama:** Hosted cloud inference gives ~0.8–1.0s latency with zero local GPU load; local Ollama (`llama3.2`) runs offline with full privacy but takes ~8–13s per prompt on my laptop and can miss niche acronyms (RAG).
- **LangChain abstraction:** Putting provider selection inside `studybuddy/llm.py` (`LLM_PROVIDER`) lets the rest of StudyBuddy swap between `groq` and `ollama` with one config line.

## 3-Prompt Benchmark Results
| Model | Prompt # | Latency (s) | Quality (1-5) | Notes |
| --- | --- | ---: | ---: | --- |
| groq-large (`openai/gpt-oss-120b`) | P1 | 0.92 | 5 | Clear goal-oriented agent definition |
| groq-large (`openai/gpt-oss-120b`) | P2 | 0.83 | 5 | Crisp grounded-retrieval bullets |
| groq-large (`openai/gpt-oss-120b`) | P3 | 1.25 | 5 | Typed signature (`str`, `int` -> `list[str]`) |
| groq-small (`openai/gpt-oss-20b`) | P1 | 0.56 | 4 | Fast autonomous-system framing |
| groq-small (`openai/gpt-oss-20b`) | P2 | 1.08 | 4 | Solid grounded-response summary |
| groq-small (`openai/gpt-oss-20b`) | P3 | 0.73 | 4 | Clean docstring, untyped signature |
| ollama-local (`llama3.2`) | P1 | 12.93 | 4 | Good basic definition, ~13s local latency |
| ollama-local (`llama3.2`) | P2 | 11.02 | 2 | Said it couldn't find info on "RAG" |
| ollama-local (`llama3.2`) | P3 | 8.23 | 4 | Clean untyped function + docstring |

## Choice for StudyBuddy
- **Picked:** `openai/gpt-oss-120b` via Groq as the default in `studybuddy/llm.py` for the strongest answer quality and typed code (~1.00s avg), while keeping `openai/gpt-oss-20b` (~0.79s avg) and local `ollama` (`llama3.2`, ~10.73s avg) ready behind `LLM_PROVIDER` for speed or offline testing.
