# Task 001 — Recommendation Service Restructure

## Status
`complete`

## Goal
Convert `recommendation-service/app/` from two duplicated entry points (`main.py` for Bedrock, `local_main.py` for all other providers) into a single, properly layered Python package.

## Problem
`main.py` and `local_main.py` share ~80% of their code (same agent prompt, same endpoint logic, same tool wiring). The only difference is which LLM backend is instantiated. This makes every prompt or logic change a two-file edit and makes the codebase harder to navigate.

## Acceptance criteria
- [ ] Single `app/main.py` entry point works for all providers (mock, gemini, ollama, openai, bedrock)
- [ ] `local_main.py` and `tools.py` deleted
- [ ] LLM selection isolated in `app/llm/factory.py`
- [ ] Agent prompt isolated in `app/agent/prompts.py`
- [ ] Agent builder isolated in `app/agent/executor.py`
- [ ] Tool definitions moved to `app/tools/menu_tools.py`
- [ ] All config via `app/config.py` (pydantic-settings); no hardcoded URLs
- [ ] `docker-compose.yml` local entry no longer overrides `command:`
- [ ] `CLAUDE.md` updated to reflect new structure

## Out of scope
- LangGraph migration
- Model upgrades
- Go or frontend changes

## References
- Plan: `ai/plans/plan_001_recommendation_api.md`
- Review: `ai/reviews/review_001_recommendation_api.md`
