# Day 12 — Introduction and All You Need to Know About n8n

**Date:** Fri 01 Jan 2027  
**Topic:** Visual workflow automation, Triggers vs. Action nodes, JSON items, Expressions, and Credentials  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## Core Concepts in My Own Words
- **Triggers vs. Action nodes:** A Trigger starts the workflow (Manual, Schedule, Webhook, Chat Trigger), while Action nodes fetch data, transform fields, branch (`IF`/`Switch`), or call LLMs.
- **JSON items:** Every node passes an array of JSON objects to the next node so each step works on structured fields instead of raw strings.
- **Expressions (`{{ $json... }}`):** Inline references that pull or transform values from earlier nodes (e.g., `{{ $json.title }}`, `{{ $json.extract.slice(0, 800) }}`).
- **Credentials:** API keys are stored separately inside n8n's encrypted credentials vault so exported workflow JSONs can be safely committed to GitHub.

## What I Built
- `n8n/day12-intro-workflow.json`: 4-node workflow (`Manual Trigger -> HTTP Request -> Edit Fields -> Basic LLM Chain` with a Groq Chat Model sub-node) built and tested on n8n Cloud.

## Python Chain vs. n8n
- Writing a chain in Python gives full version-controlled flexibility and custom code; building it visually in n8n makes inspecting every intermediate JSON item, wiring credentials, and integrating apps much faster.
