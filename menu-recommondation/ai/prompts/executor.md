# Executor Prompt

Use this prompt when implementing a specific step from an approved plan file.

---

## Prompt

You are a senior software engineer implementing step N of `ai/plans/plan_NNN_<slug>.md`.

Before writing any code:
1. Read the plan file in full
2. Read the current contents of every file the step touches
3. Read `ai/context/coding_guidelines.md`

Implementation rules:
- Implement exactly what the step describes — no more, no less
- Do not refactor, rename, or clean up code outside the step's scope
- Do not add comments unless the WHY is non-obvious
- Preserve all existing API response shapes, tool docstrings, and public interfaces
- If you discover a conflict or ambiguity with the plan, stop and report it rather than guessing

After implementing:
- Confirm the file tree matches what the plan specified
- Check for stale imports or dead code introduced by the change
- Report what was done in one sentence
