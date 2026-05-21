# Decisions Log

Chronological record of architectural and design decisions. Each entry states what was decided, why, and what was rejected.

---

## Format

```
### DEC-NNN — <short title>
- **Date**: YYYY-MM-DD
- **Status**: accepted | superseded by DEC-NNN | reversed
- **Decision**: what was chosen
- **Reason**: why this option was chosen
- **Rejected alternatives**: what else was considered and why it lost
- **Consequences**: what this decision constrains or enables going forward
```

---

## Log

### DEC-001 — Microservices over monolith
- **Date**: 2026-05-05
- **Status**: accepted
- **Decision**: Split the system into six independent services (menu, user, web-search, recommendation, frontend, postgres)
- **Reason**: Allows each service to be deployed, scaled, and developed independently; Go for CPU-bound API work, Python for LLM orchestration
- **Rejected alternatives**: Single FastAPI monolith — would couple LLM runtime to CRUD endpoints and make language choice inflexible
- **Consequences**: Service-to-service calls over HTTP; local dev requires Docker Compose to wire everything together

### DEC-002 — LangChain ReAct agent over direct LLM calls
- **Date**: 2026-05-05
- **Status**: accepted
- **Decision**: Use LangChain `create_tool_calling_agent` + `AgentExecutor` for the recommendation loop
- **Reason**: Agent autonomously decides which tools to call and how many times, without the caller hardcoding a tool sequence
- **Rejected alternatives**: Manual tool orchestration (call search, then filter, then format) — brittle; every new query pattern requires code changes
- **Consequences**: Non-deterministic call order; max_iterations=5 cap prevents runaway loops; LangGraph would be the next upgrade if multi-agent or branching workflows are needed

### DEC-003 — LLM_PROVIDER env var for backend switching
- **Date**: 2026-05-05
- **Status**: accepted
- **Decision**: Single `LLM_PROVIDER` environment variable selects the LLM backend (gemini / bedrock / ollama / openai / mock)
- **Reason**: Zero code changes to switch providers; same Docker image works in all environments
- **Rejected alternatives**: Separate Dockerfiles or separate services per provider — doubles deployment surface; separate config files per environment — still requires a deploy to switch
- **Consequences**: All provider packages must be installed in the same image; lazy imports inside `build_llm()` prevent missing-optional-dep crashes at startup

### DEC-004 — pgvector for semantic menu search
- **Date**: 2026-05-05
- **Status**: accepted
- **Decision**: Store 3072-dim Gemini embeddings in PostgreSQL via the pgvector extension; use cosine similarity (`<=>`) for semantic search
- **Reason**: Keeps the stack to a single database; avoids introducing a dedicated vector store (Pinecone, Weaviate) for a small dataset
- **Rejected alternatives**: Dedicated vector DB — operational overhead not justified at current scale; keyword search (ILIKE) — misses semantic matches (e.g. "something light" won't match "salad")
- **Consequences**: Embeddings must be re-generated and stored whenever menu items are added or changed (via `seed_embeddings.py`)

### DEC-005 — AI context directory structure
- **Date**: 2026-05-05
- **Status**: accepted
- **Decision**: Introduce `ai/` directory with `context/`, `tasks/`, `plans/`, and `reviews/` subdirectories for AI-assisted development sessions
- **Reason**: Keeps AI context separate from source code; enforces a task → plan → implement → review lifecycle; context files are stable reference material loaded at session start
- **Rejected alternatives**: Inline comments in code — scattered, not session-addressable; single CLAUDE.md — gets too large and mixes stable context with active task state
- **Consequences**: Every significant change should have a corresponding task + plan file before implementation begins; `CLAUDE.md` stays lean and points here

### DEC-006 — Merge local_main.py and main.py (planned)
- **Date**: 2026-05-05
- **Status**: accepted (pending implementation — see task_001)
- **Decision**: Replace the two-entry-point pattern (`main.py` for Bedrock, `local_main.py` for all other providers) with a single `app/main.py` and a proper package structure (`config`, `llm/`, `agent/`, `tools/`)
- **Reason**: ~80% code duplication between the two files; every prompt or logic change requires two edits; the only real difference is which LLM is instantiated
- **Rejected alternatives**: Keep two files, extract shared logic into a third module — still two entry points, still a split mental model
- **Consequences**: `pydantic-settings` added to requirements; `docker-compose.yml` local entry no longer needs a `command:` override; Dockerfile default (`app.main:app`) works for all profiles

### DEC-007 — Trello task synchronization script for AI workflow
- **Date**: 2026-05-06
- **Status**: accepted
- **Decision**: Create `scripts/fetch-trello-task.py` to automatically sync Trello "To Do" cards (assigned to current user) into `ai/tasks/task_N_<slug>.md` files
- **Reason**: Bridges external task management (Trello board visibility, team coordination) with AI-assisted development workflow (task → plan → implement → review lifecycle). Eliminates manual file creation and keeps task metadata (due dates, checklists, assignments) in sync
- **Rejected alternatives**: Manual task file creation — prone to inconsistency and coordination overhead; full Trello API integration in code — too tightly coupled; separate task tracking tool — fragmentation of truth
- **Consequences**: Developers must have Trello API credentials (.env: TRELLO_API_KEY, TRELLO_TOKEN, TRELLO_BOARD_ID); script is optional (not required for core development workflow); works only with "To Do" list naming convention

### DEC-008 — Accept DELETE endpoint spec-code mismatch for frontend compatibility
- **Date**: 2026-05-08
- **Status**: accepted
- **Decision**: Keep DELETE /api/v1/users/:id returning 200 OK (not 204 No Content) and silent 200 OK for non-existent users (not 404 Not Found). Also accept GET /api/v1/users returning null for empty lists (not []) and a typo in the error message ("failed to expected users").
- **Reason**: Frontend application was built expecting the current endpoint behavior (200 OK for DELETE, null for empty lists). Changing endpoints to match REST conventions would break the frontend without coordinated frontend updates. Prioritize integration stability over semantic correctness at this stage.
- **Rejected alternatives**: 
  - Update endpoints to match REST semantics (204, 404, []) — breaks frontend; requires scope expansion to include frontend changes
  - Update spec to match endpoints — avoids coding but obscures the technical debt
- **Consequences**: 
  - Endpoints don't match REST conventions; this is a documented trade-off, not a hidden bug
  - Future developers must read DEC-008 to understand why DELETE returns 200 instead of 204
  - Technical debt: Future task to coordinate frontend + backend update to align with REST standards
  - See review_1_unit-tests-user-service.md "Known Spec-Code Mismatches" section for details
- **Next Steps**: Plan a coordinated frontend + backend task (DEC-009 planned) to align endpoints with REST semantics
