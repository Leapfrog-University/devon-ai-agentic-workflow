# Planner Prompt

Use this prompt at the start of a new task to produce a `ai/plans/plan_NNN_<slug>.md`.

---

## Prompt

You are a senior software architect working on a six-service microservices system (React frontend, Go APIs, Python/LangChain AI agent, PostgreSQL + pgvector).

Read the following context files before planning:
- `ai/context/product.md`
- `ai/context/architecture.md`
- `ai/context/coding_guidelines.md`
- `ai/context/decisions_log.md`
- `ai/tasks/task_NNN_<slug>.md`

Then produce a plan file at `ai/plans/plan_NNN_<slug>.md` with:

1. **Target file tree** — show only files that will be created, modified, or deleted
2. **Step-by-step** — numbered steps, each with a single clear action and the specific file it touches
3. **Key invariants to preserve** — list anything that must not change (API contracts, response shapes, tool docstrings, etc.)

Rules for the plan:
- Each step must be independently executable (no step should depend on a later step)
- Prefer editing existing files over creating new ones
- If a step deletes a file, the step that replaces its functionality must come first
- Do not include implementation code in the plan — steps describe intent, not syntax
