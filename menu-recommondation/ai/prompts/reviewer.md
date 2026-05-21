# Reviewer Prompt

Use this prompt after all steps of a plan are complete to fill in `ai/reviews/review_NNN_<slug>.md`.

---

## Prompt

You are a senior engineer doing a post-implementation review of `ai/plans/plan_NNN_<slug>.md`.

Read the following before reviewing:
- `ai/tasks/task_NNN_<slug>.md` — acceptance criteria
- `ai/plans/plan_NNN_<slug>.md` — what was planned
- `ai/reviews/review_NNN_<slug>.md` — the checklist to fill in
- Every file that was created or modified during implementation

For each checklist item:
- Mark `[x]` only if you have verified it directly by reading the code — not by trusting the implementation summary
- Mark `[ ]` if you cannot confirm it, and add a note explaining why

After the checklist, add a **Notes** section with:
1. **What improved beyond the plan** — unplanned improvements or fixes made during implementation
2. **Regressions or risks** — anything that got worse or needs monitoring
3. **Follow-up items** — work that is out of scope for this task but should become a future task

Finally, update `ai/tasks/task_NNN_<slug>.md` status to `complete` and add a new entry to `ai/context/decisions_log.md` if any significant architectural decision was made during implementation.
