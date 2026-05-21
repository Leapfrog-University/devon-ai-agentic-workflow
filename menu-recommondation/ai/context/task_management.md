# Task Management Strategy

How work flows from external tools (Trello, tickets) into Claude Code's AI-assisted development workflow.

---

## Overview

This project uses a **hybrid task management** approach:
- **Trello board** — Team visibility, due dates, assignments, discussions
- **`ai/tasks/` files** — AI-driven development with structured task → plan → implement → review lifecycle

**Related Decision**: [DEC-007 — Trello task synchronization script for AI workflow](decisions_log.md)

---

## Why Two Systems?

### Trello Board (External)

**Purpose**: Team coordination, visibility, stakeholder communication

**Strengths**:
- Shared team view (who's working on what)
- Due dates, assignments, prioritization
- Comments, card attachments (discussion history)
- Integration with Slack/calendar

**Limitation**: Not optimized for AI-assisted development

### Task Files (Internal)

**Purpose**: AI-driven implementation workflow

**Strengths**:
- Structured goal + acceptance criteria (testable)
- Versioned in git (diff history, reviews)
- Forms the input to planning → implementation → review lifecycle
- Paired with plan files and review files

**Limitation**: Not suitable for team-level project management

### The Bridge

The `sync-trello` skill automatically creates/updates task files from Trello cards, so developers don't manually duplicate information.

---

## Workflow

### 1. Create a Trello Card (Team Lead or PM)

**On the Trello board "To Do" list:**

```
Card Title: "Extract menu embedding dimension from hardcoded 3072"
Assigned to: Nadeeshan
Due Date: Friday
Description:
  We've hardcoded embedding_dim = 3072 in the code. Should be configurable.
  
  Acceptance Criteria:
  - [ ] embedding_dim read from env var
  - [ ] Defaults to 3072 if not set
  - [ ] All services (menu-service, recommendation-service) use same dim
  - [ ] Tests pass with both defaults and custom dims
  - [ ] No breaking changes to stored embeddings
  
  Related:
  - Blocks: "Add custom embedding model support" (future task)
```

### 2. Sync Trello → Task File

**In your Claude session:**

```bash
/sync-trello
```

This runs `scripts/fetch-trello-task.py`, which:
1. Fetches all "To Do" cards assigned to you
2. For each card, creates/updates a file: `ai/tasks/task_NNN_<slug>.md`
3. Extracts title, description, due date, acceptance criteria
4. Returns a summary

**Example output:**
```
✅ Synced 3 tasks to ai/tasks/:
  - task_001_extract_embedding_dimension.md (new)
  - task_002_add_trello_sync_skill.md (updated)
  - task_003_refactor_dockerfile.md (unchanged)
```

### 3. Review Task File

**File: `ai/tasks/task_001_extract_embedding_dimension.md`**

```markdown
# Task 001: Extract menu embedding dimension from hardcoded 3072

## Goal
Embedding dimension is currently hardcoded in multiple services. 
Make it configurable via environment variable for flexibility.

## Acceptance Criteria
- [ ] embedding_dim read from env var
- [ ] Defaults to 3072 if not set
- [ ] All services (menu-service, recommendation-service) use same dim
- [ ] Tests pass with both defaults and custom dims
- [ ] No breaking changes to stored embeddings

## Scope
- INCLUDED: menu-service, recommendation-service, config modules
- EXCLUDED: Vector store logic (just read the var), embedding API selection

## Constraints
- Must not require re-seeding embeddings in production
- Backward compatible: existing deployments with embedding_dim=3072 must work

## Success Metrics
- `docker compose up` works with both `EMBEDDING_DIM=3072` and unset
- All tests pass
```

If anything is missing or unclear, you can edit the task file directly. The task file is the source of truth for Claude Code sessions (Trello is for team visibility).

### 4. Create a Plan

**In your Claude session:**

```bash
you> Read ai/tasks/task_001_extract_embedding_dimension.md and ai/context/*.md
you> Create a detailed implementation plan in ai/plans/plan_001_extract_embedding_dimension.md

Plan should include:
- Which files change (menu-service config, recommendation-service config, tests)
- Step-by-step implementation (each ~1 hour)
- Testing strategy
- Risk assessment
```

Claude generates: `ai/plans/plan_001_extract_embedding_dimension.md`

### 5. Implement Step-by-Step

```bash
you> Implement step 1: Add embedding_dim config to menu-service

Follow these rules:
- Only modify files listed in the plan
- Don't refactor beyond this step's scope
- Run tests after completion
```

Repeat for each step in the plan.

### 6. Review & Sign Off

```bash
you> Use ai/prompts/reviewer.md to create ai/reviews/review_001_extract_embedding_dimension.md

Verify:
- All steps from plan completed
- No unintended file changes
- Tests pass (unit + integration)
- No breaking API changes
```

### 7. Commit All Artifacts

```bash
git add ai/tasks/task_001* ai/plans/plan_001* ai/reviews/review_001*
git commit -m "Task 001: Extract embedding dimension to env var

- Made embedding_dim configurable across all services
- Defaults to 3072 for backward compatibility
- All tests passing, no breaking changes

See ai/reviews/review_001_extract_embedding_dimension.md"

git push origin main
```

### 8. Mark Done on Trello

Move the card from "To Do" → "Done" so the team knows the task is complete.

---

## When Sync-Trello Isn't Available

If `/sync-trello` skill isn't working, you can manually create a task file:

**File: `ai/tasks/task_NNN_<slug>.md`**

```markdown
# Task NNN: <Title>

## Goal
[One paragraph: what needs to be done and why]

## Acceptance Criteria
- [ ] Criterion 1 (measurable outcome)
- [ ] Criterion 2 (passes test/review)
- [ ] Criterion 3 (no breaking changes)

## Scope
- INCLUDED: [modules, services, files]
- EXCLUDED: [what's out of scope]

## Constraints
- Performance requirements
- Backward compatibility
- Security considerations

## Success Metrics
- How will we verify this is done?
```

**Naming convention**: `task_NNN_<slug>.md`
- NNN: Sequential number (001, 002, 003, ...)
- slug: Kebab-case title (e.g., `extract-embedding-dimension`)

---

## Task File Metadata (Advanced)

If you want to track additional metadata (due dates, priority, estimate), add optional YAML frontmatter:

```markdown
---
title: Extract embedding dimension from hardcoded 3072
due_date: 2026-05-10
priority: high
estimate_hours: 4
trello_card: https://trello.com/c/abc123/1
---

# Task 001: Extract embedding dimension from hardcoded 3072
...
```

Claude Code doesn't require this, but it can be useful for tracking priority and historical estimates.

---

## Multi-Task Workflows

If a Trello epic spans multiple tasks, create separate task files but link them:

**File: `ai/tasks/task_010_auth_system_phase_1.md`**
```markdown
# Task 010: Auth System — Phase 1 (JWT middleware)

...

## Related Tasks
- Blocks: task_011_auth_system_phase_2.md (token refresh)
- Blocks: task_012_auth_system_phase_3.md (role-based access)
```

In Claude CLI, you can reference these relationships:
```bash
you> What are the blockers for task_011?
claude> task_010 must complete first (JWT middleware foundation)
```

---

## Best Practices

### ✅ DO

- **Link task files to Trello cards** (via URL in metadata or comments)
- **Keep task goal to 1-2 sentences** — specificity comes in acceptance criteria
- **Update task files if requirements change** — they're source of truth for implementation
- **Commit task files with code changes** — enables blame/history
- **Review task + plan together** before implementation — prevents surprises

### ❌ DON'T

- **Create task files for every tiny bug** — use for features/refactors/significant work only
- **Copy Trello description verbatim** — clean up acceptance criteria for testability
- **Leave outdated task files** — if requirements changed, update the file or mark as superseded
- **Implement without a plan** — task → plan → implement is mandatory for non-trivial work
- **Keep task state only in Trello** — Trello is for team visibility; task files are for AI sessions

---

## Troubleshooting

### `/sync-trello` returns "Unknown command"

**Issue**: Skill not registered in Claude Code

**Solution**:
```bash
# Check if skill exists
ls -la .claude/skills/

# If missing, create it (or contact team lead)
# Temporary workaround: manually create task files in ai/tasks/
```

### Trello card description is too vague

**Solution**: Don't wait for clarification. Edit the task file directly:
```bash
# Improve the acceptance criteria
vi ai/tasks/task_NNN_<slug>.md

# Then ask Claude for a plan based on improved file
you> I've clarified the task file. Create a plan for task_NNN.
```

### Multiple team members working on overlapping tasks

**Solution**: Use separate task files with clear scope boundaries
```markdown
# Task 101: Refactor menu-service config (Nadeeshan)
# Task 102: Refactor recommendation-service config (Alice)

Scope: Each handles its own service, both use same env var name
```

---

## Integration with AI Methodology

This task management strategy is part of the universal **Task → Plan → Execute → Review** lifecycle documented in [ai/AI_METHODOLOGY_SUMMARY.md](../AI_METHODOLOGY_SUMMARY.md).

**Key principles**:
1. Every non-trivial change starts with a task file (goal + acceptance criteria)
2. Plan is written before implementation begins
3. Each implementation step is reviewed before moving to the next
4. All artifacts (task, plan, review) are committed to git

---

## Related Decisions & References

- [DEC-007: Trello task synchronization script for AI workflow](decisions_log.md)
- [AI Methodology: Task Definition (Phase 1)](../AI_METHODOLOGY_SUMMARY.md)
- [CLAUDE.md: Task Management Commands](/../../CLAUDE.md)
