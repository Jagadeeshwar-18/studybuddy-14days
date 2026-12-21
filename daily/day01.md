# Day 1 — What Is an AI Agent? AI vs ML vs DL vs GenAI

**Date:** Mon, 21 Dec 2026  
**Topic:** AI Agents, Generative AI Fundamentals & StudyBuddy Setup  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## 1. AI Agent vs. Chatbot
- **Chatbot:** Responds to a user prompt with text (single request → reply).
- **AI Agent:** Uses an LLM as a reasoning engine to decide steps, call external tools/APIs, inspect results, and act toward a goal.

## 2. The Four Circles (AI → ML → DL → GenAI)
- **Artificial Intelligence (AI):** Systems designed to perform tasks requiring human-like intelligence.
  - *Examples:* Rule-based chess engines, expert diagnostic systems.
- **Machine Learning (ML):** Algorithms that learn patterns from data instead of explicit rules.
  - *Examples:* Email spam filters, house-price regression models.
- **Deep Learning (DL):** ML using multi-layer neural networks.
  - *Examples:* Face unlock, speech-to-text recognition.
- **Generative AI (GenAI):** DL models that generate new content (text, images, code, audio).
  - *Examples:* ChatGPT / Gemini, Stable Diffusion.
- *Where AI Agents sit:* On top of GenAI/LLMs, pairing reasoning with tool execution and memory.

## 3. How LLMs Work & Are Trained
- **Core mechanism:** Predicts the next token (word/sub-word chunk) inside a fixed **context window**.
- **Training pipeline:**
  1. **Pre-training:** Next-token prediction on massive text corpora.
  2. **Instruction tuning (SFT):** Fine-tuning on prompt-response examples to follow instructions.
  3. **Alignment (RLHF / DPO):** Shaping outputs using human preferences for helpfulness and safety.
- **Open vs. Closed models:** Open (Llama, Gemma, Mistral) vs. Closed (GPT, Gemini, Claude).
- **Known limitation:** **Hallucinations**—LLMs can sound confident while stating incorrect facts.

## 4. Public RAG Corpus Added (`data/`)
- `data/attention_is_all_you_need.pdf` — Original Transformer paper (arXiv:1706.03762).
- `data/llm_wikipedia.html` — Wikipedia overview of Large Language Models.
- `data/rag_wikipedia.html` — Wikipedia overview of Retrieval-Augmented Generation.

## 5. My Verification Log
- **Two-run variance test:** Prompt: *"Explain embeddings in 2 sentences for a beginner."* Run 1 framed embeddings as "GPS coordinates for meaning," while Run 2 compared them to "library catalog numbers that group similar topics together." Both kept the core meaning accurate, demonstrating probabilistic next-token sampling.
- **Hallucination caught:** When asked for exact local bus departure times and fare details for a niche suburban route without live search enabled, the base LLM fabricated plausible-sounding timestamps and prices that do not match the actual schedule. This highlights why grounding/RAG (Days 8–11) is necessary.
- **Paper drawing photo:** Attached in the Day 1 LinkedIn post (`#14DaysOfAIAgents`).
