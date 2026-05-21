# CLAUDE.md

Guidance for Claude Code (Claude CLI) when working with this repository.

## Quick Start

**New to Claude Code?** Start with [ai/AI_METHODOLOGY_SUMMARY.md](ai/AI_METHODOLOGY_SUMMARY.md) — a universal guide to task → plan → implement → review workflows.

**Working on a task?** Follow this flow:
1. Load context files from `ai/context/` (see "Project Context Files" below)
2. Read your task file in `ai/tasks/task_NNN_*.md`
3. Create a plan using `ai/prompts/planner.md` before coding
4. Implement step-by-step, testing after each step
5. Review using `ai/prompts/reviewer.md` when done
6. Commit all artifacts (task, plan, review files)

## Commands

### Full Stack (Docker Compose)
```bash
# Start all services (local dev — uses Gemini/Ollama)
docker compose --profile local up --build

# Start all services (production — uses AWS Bedrock)
docker compose --profile prod up --build

# Tear down
docker compose down -v
```

### Frontend (React + Vite, port 5173)
```bash
cd frontend
npm install
npm run dev       # dev server
npm run build     # production build
npm run lint      # ESLint
```

### Go Services (menu-service, user-service, web-search-service)
```bash
cd menu-service   # or user-service / web-search-service
go build ./cmd/api/...
go run ./cmd/api/...
go test ./...
```

### Python Recommendation Service (port 8000)
```bash
cd recommendation-service
pip install -r requirements.txt

# Single entry point for all providers — set LLM_PROVIDER before running
LLM_PROVIDER=gemini uvicorn app.main:app --reload --port 8000
```

### Database / Embeddings
```bash
# Re-seed embeddings (requires GOOGLE_API_KEY)
cd init-scripts
python seed_embeddings.py
```

### Task Management: Sync Trello to AI Context

Use the `/sync-trello` skill to sync Trello "To Do" cards into `ai/tasks/`:

```bash
/sync-trello
```

**See [ai/context/task_management.md](ai/context/task_management.md)** for the full workflow, requirements, and manual task file creation.

## Project Context Files

Load these files at the start of each Claude session. Located in `ai/context/`:

| File | Purpose |
|------|---------|
| [product.md](ai/context/product.md) | What the product does, user flows, personas, key decisions |
| [architecture.md](ai/context/architecture.md) | Service map, data model, LLM provider switching, deployment |
| [coding_guidelines.md](ai/context/coding_guidelines.md) | Language conventions (Python, Go, React, API design) |
| [decisions_log.md](ai/context/decisions_log.md) | Chronological log of architectural decisions + rationale |
| [agents.md](ai/context/agents.md) | Agent patterns: LangChain ReAct, tool docstrings, observability |
| [task_management.md](ai/context/task_management.md) | Trello sync workflow, task file templates, best practices |
| [testing_strategy.md](ai/context/testing_strategy.md) | Unit/integration/E2E tests, mocking patterns, CI/CD setup |

**Load in order**: product.md → architecture.md → coding_guidelines.md → (others as needed)

## Presentations & Executive Materials

Shareable decks for stakeholders, leadership, and external presentations:

| File | Purpose |
|------|---------|
| [ai/presentations/generate_pptx.py](ai/presentations/generate_pptx.py) | Python script to generate PowerPoint presentations from markdown content |
| [ai/presentations/AI_Agentic_Development_Claude_Code.pptx](ai/presentations/AI_Agentic_Development_Claude_Code.pptx) | Executive briefing on AI-Assisted Development (9 slides, infographic-rich, concise for top management) |
| [ai/presentations/AI_Agentic_Development_Generic_Executive_Brief.md](ai/presentations/AI_Agentic_Development_Generic_Executive_Brief.md) | Source markdown for the presentation (editable) |

**To regenerate the presentation after editing the markdown:**
```bash
python3 ai/presentations/generate_pptx.py
```

**See [ai/context/presentations.md](ai/context/presentations.md)** for detailed guide on creating, customizing, and updating presentations.

## Before You Code

**Task workflow checklist:**
- [ ] Read context files from `ai/context/` (product → architecture → coding_guidelines)
- [ ] Review task file in `ai/tasks/task_NNN_*.md`
- [ ] Create implementation plan in `ai/plans/` **before coding**
- [ ] Implement step-by-step, test after each step
- [ ] Fill review checklist in `ai/reviews/` when done
- [ ] Commit all artifacts (task, plan, review)

## Quality Gates & Review Checkpoints

**Before committing**, verify:

**Code Quality**: >80% test coverage, no N+1 queries, configurations externalized, imports in package.json/requirements.txt/go.mod  
**Testing**: Unit tests + integration tests pass, error paths covered  
**API Contracts**: No breaking changes, schema migrations documented  
**Observability**: Error cases logged with context, API calls traced  

**For agent-based features** (like recommendation service):
- Tool docstrings are clear and sent verbatim to LLM
- Agent respects max_iterations (see [agents.md](ai/context/agents.md))
- Tool failures handled gracefully with fallbacks

**Full checklist** in [AI_METHODOLOGY_SUMMARY.md Part 6](ai/AI_METHODOLOGY_SUMMARY.md) — Quality Gates Checklist.

## Rules
- Always write a plan file before coding
- Keep functions small and modular
- Avoid rewriting entire files