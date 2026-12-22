# Day 2 — Set Up and Make Your First LLM Call

**Date:** Tue, 22 Dec 2026
**Topic:** Virtual environments, LangChain, `.env`, messages & temperature
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Learned
- **Virtual environments (`.venv`):** Isolate project packages from the global Python install.
- **LangChain:** Unified interface (`invoke`, system/human/AI messages) across LLM providers.
- **Secrets:** API keys stay strictly in `.env` (gitignored); only `.env.example` is committed.
- **Temperature:** `0` is deterministic and steady; `1` increases randomness and creativity.

## What I Built
- `studybuddy/llm.py` with reusable `get_llm()` supporting `GROQ_MODEL` override (defaulting to `openai/gpt-oss-120b`).
- `daily/day02_run.py` testing 3 personas (Patient Teacher, Strict Examiner, Cricket Friend) and comparing `temperature=0` vs `temperature=1`.
- `requirements.txt` capturing isolated `.venv` dependencies.

## Observations (Temperature 0 vs 1)
- At **temperature = 0**, the Cricket Friend answer stayed literal and predictable.
- At **temperature = 1**, phrasing became noticeably more playful and varied.
