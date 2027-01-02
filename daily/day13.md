# Day 13 — Building Your First AI Agent in n8n (StudyBuddy v0.3)

**Date:** Sat 02 Jan 2027  
**Topic:** AI Agent node vs. Basic LLM Chain, Chat Model + Simple Memory + Tools sub-nodes, System Message, and execution logs  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `n8n/day13-studybuddy-agent.json`: **StudyBuddy v0.3** autonomous agent on n8n Cloud wired with:
  - **Trigger:** Chat Trigger (`When chat message received`)
  - **Brain:** Google Gemini Chat Model (`gemini-2.5-flash` via n8n Cloud Gateway credits)
  - **Memory:** Simple Memory (Context Window Length = `5`)
  - **Tools:** Wikipedia & Calculator
  - **System Message:** Beginner-friendly persona (<150 words), explicit tool rules, ends with a check-your-understanding question.

## 4-Turn Test Results
| Turn | Message | Tool / Memory Used | Passed? |
| --- | --- | --- | --- |
| 1 | "Hi! Today I am studying attention mechanisms." | Stored in Simple Memory | Yes |
| 2 | "Who introduced the Transformer paper and when?" | Wikipedia tool | Yes |
| 3 | "If an attention matrix is 512 by 512, how many cells is that?" | Calculator tool (`262144`) | Yes |
| 4 | "What topic did I say I am studying today?" | Simple Memory recall (`attention mechanisms`) | Yes |

## Fixed Workflow vs. AI Agent
- Use a **fixed workflow** when every step is predictable and repeatable; use an **AI Agent** when the input varies and the model needs to decide which tool to call and loop until it has an answer.
