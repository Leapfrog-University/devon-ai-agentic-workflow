# Claude Code CLI Showcase: Task 1

## Concrete Showcase — Task 1: User Service Unit Tests

This task was completed end-to-end using Claude Code CLI with structured planning and
orchestration. It surfaces the key insights needed for understanding the structured workflow approach.

### The Task

**Title**: *"As a developer, I want unit tests for user service APIs so that I can
ensure reliability and prevent regressions"*

**Scope**: Write unit tests for four Go HTTP endpoints in `user-service`:
- `GET /api/v1/users/:id` — retrieve a user profile
- `POST /api/v1/users` — create or upsert a user profile
- `GET /api/v1/users` — retrieve all users
- `DELETE /api/v1/users/:id` — delete a user

**Acceptance Criteria**:
- All endpoints covered with major test scenarios
- Tests validate HTTP status codes AND response bodies
- No real database calls (all dependencies mocked)
- ≥80% code coverage
- Table-driven tests, follows Go conventions

**Test Scenarios Specified**:
| Endpoint | Scenario | Expected Status |
|----------|----------|-----------------|
| GET /:id | Valid ID | 200 OK |
| GET /:id | Non-existent user | 404 Not Found |
| GET /:id | Invalid ID | 400 Bad Request |
| POST | Valid payload | 201 Created |
| POST | Upsert existing | 200 OK |
| POST | Malformed JSON | 400 Bad Request |
| GET all | Has users | 200 OK |
| GET all | Empty list | 200 OK |
| DELETE | Success | 204 No Content |
| DELETE | Non-existent user | 404 Not Found |
| DELETE | Invalid ID | 400 Bad Request |

### How Task Intake Worked

Tasks don't get transcribed manually. The Trello board is the SSOT (single source of 
truth). The `/sync-trello` command automates pulling tasks:

```bash
/sync-trello
```

What happens:
1. Authenticates with Trello API (credentials from `.env`)
2. Finds the configured board and "To Do" list
3. Filters cards assigned to your user ID
4. For each card: extracts title, description, checklists (becomes acceptance criteria),
   labels, due date
5. Writes each as `ai/tasks/task_N_<slug>.md` with structured metadata

This produced `ai/tasks/task_1_as-a-developer,-i-want-unit-tests-for-us.md` automatically.

**The `/sync-trello` skill**: A Claude Code skill that wraps the task-pulling workflow.
Run it anytime from a Claude Code CLI session to refresh your task list from Trello.
See `CLAUDE.md` for setup requirements (Trello credentials in `.env`).

---

## Setting Up the /sync-trello Skill

The `/sync-trello` skill automates task intake from your Trello board. Follow these steps to enable it:

### Step 1: Get Trello API Credentials

1. Go to [Trello's API Management Console](https://trello.com/app-key)
2. Copy your **API Key** (displayed on the page)
3. Click "Token" next to your API Key
4. Generate a new token (or copy existing)
5. Note your **Board ID**:
   - Open your Trello board in a browser
   - The URL is: `https://trello.com/b/BOARD_ID/board-name`
   - Copy the `BOARD_ID` part

### Step 2: Configure Environment Variables

Create or update `.env` in your project root:

```bash
# Trello API credentials
TRELLO_API_KEY=your_api_key_here
TRELLO_TOKEN=your_token_here
TRELLO_BOARD_ID=your_board_id_here
```

**⚠️ Security**: Never commit `.env` to git. Add to `.gitignore`:
```bash
echo ".env" >> .gitignore
git add .gitignore && git commit -m "chore: add .env to gitignore"
```

### Step 3: Verify Your Trello Board Structure

The skill expects:
- A list named **"To Do"** in your Trello board
- Cards assigned to you in that list
- Each card has:
  - **Title**: Task description
  - **Description**: Optional detailed context
  - **Checklists**: Converted to acceptance criteria
  - **Labels**: Optional (stored in task metadata)
  - **Due Date**: Optional (stored in task metadata)

### Step 4: Run the Skill

From a Claude Code CLI session:

```bash
claude

you> /sync-trello

claude> 🔍 Fetching your Trello profile...
        ✓ Logged in as: Your Name
        🔍 Fetching board lists...
        ✓ Found 'To Do' list
        🔍 Fetching cards assigned to you...
        ✓ Found 3 card(s) assigned to you
        
        ✓ Created ai/tasks/task_1_user-service-unit-tests.md
        ✓ Created ai/tasks/task_2_api-filtering.md
        ✓ Created ai/tasks/task_3_caching-layer.md
        
        ✅ Generated 3 task file(s) in ai/tasks/
```

### Step 5: Review Generated Task Files

Each generated task file follows the template:

```markdown
# Task NNN: <Title from Trello card>

## Goal
<Description from Trello card>

## Acceptance Criteria
- [ ] Criterion 1 (from checklist)
- [ ] Criterion 2 (from checklist)
- [ ] Criterion 3 (from checklist)

## Scope
- INCLUDED: [auto-detected]
- EXCLUDED: [auto-detected from description]

## Metadata
- Trello Card ID: <ID>
- Labels: [label1, label2]
- Due Date: <date if set>
```

### Step 6: Integrate into Your Workflow

Now task intake is automated:

**Before**: Manual copy-paste from Trello → easy to miss details, inconsistent format

**After**: Run `/sync-trello` → all tasks in `ai/tasks/` → ready for planning

Your workflow now looks like:

```
Trello Board (SSOT)
      ↓
/sync-trello skill (pulls tasks)
      ↓
ai/tasks/ directory (ready for Claude Code)
      ↓
/create-plan (generates implementation plan)
      ↓
Implement & Review
      ↓
Commit + Push
```

### Troubleshooting

**"Invalid API key"**
- Verify you copied the API key correctly from [trello.com/app-key](https://trello.com/app-key)
- Check `.env` is in the project root (not in a subdirectory)

**"Board not found"**
- Verify `TRELLO_BOARD_ID` matches your Trello URL
- Ensure you have access to the board
- Try navigating to the board in the browser to confirm the ID

**"No cards found"**
- Check that cards are assigned to your user in the "To Do" list
- Unassigned cards are skipped (intentional—focus on your work)
- Verify the list is named exactly "To Do" (case-sensitive)

**".env not found"**
- Make sure `.env` is in the project root, not a subdirectory
- Run `ls -la .env` to verify it exists

### Manual Alternative

If you prefer not to use Trello integration, create task files manually:

```bash
cat > ai/tasks/task_001_<slug>.md << 'EOF'
# Task 001: <Title>

## Goal
[Problem statement]

## Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2

## Scope
- INCLUDED: [modules]
- EXCLUDED: [out of scope]

## Constraints
[Any constraints]
EOF
```

See `ai/AI_METHODOLOGY_SUMMARY.md` Part 2 for the full task template.

---

## Understanding Context Engineering

Context engineering is the practice of intentionally structuring information so that an AI
model can reason about it correctly. It's not documentation; it's design.

### What Context Engineering Is NOT

- ❌ Documenting what exists (that's documentation)
- ❌ Writing requirements in English (that's a spec, though specs are part of context)
- ❌ Adding comments to code (that's annotation)
- ❌ Providing context verbally or in prose (that's prompting)

### What Context Engineering IS

Deliberately structuring explicit, machine-readable information that:
1. **Defines what correct looks like** (the spec)
2. **Provides boundaries** (what's in scope, what's out)
3. **Includes working examples** (existing patterns, mock structures)
4. **Names the domain** (REST conventions, pgx idioms, architectural decisions)

### Task 1 as a Context Engineering Example

The bugs were caught because context was engineered explicitly:

**The Task File** (Specification as Context):
```
### DELETE /api/v1/users/:id
- Returns `204 No Content` on successful deletion
- Returns `404 Not Found` if user does not exist
```

This is not a wish list. It's a constraint. It says: "Here is what correct behavior looks
like." It's machine-readable because it can be compared against code line-by-line.

**What happened in planning:**
1. Read the spec: "DELETE success → 204 No Content"
2. Read the code: `c.JSON(http.StatusOK, ...)`
3. Compare: Mismatch.
4. Conclusion: Bug found.

**Without context engineering:**
```
You: "Write tests for the delete endpoint"
Model: [writes tests confirming the code as-is]
Result: Bug ships
```

**With context engineering:**
```
Task file: "DELETE success returns 204 No Content"
Plan: "Compare spec vs. code"
Result: Bug caught, spec comparison is the discovery mechanism
```

### Why This Matters

The model didn't fail because it's dumb. It failed because:
- Without an explicit spec, there's no "correct" to check against.
- Coverage metrics confirm behavior; they don't measure correctness.
- Domain idioms (pgx, REST conventions) aren't inferred; they're taught.

Context engineering is what makes it possible for planning to work. Without context, the
plan can't compare anything; it's just code review.

### The Three Layers of Context for This Task

| Layer | Example | Role |
|-------|---------|------|
| **Spec** | Task file with acceptance criteria | Defines correctness |
| **Architecture** | db.Querier interface, mock structure | Defines boundaries |
| **Domain** | pgx's RowsAffected() behavior, REST 204 convention | Defines idioms |

All three had to be present for planning to surface the gaps.

---

## What the Structured Workflow Found

### The Situation: Tests Exist, 100% Coverage, But Spec Compliance Unknown

Tests existed in the repo. Code coverage: **100%**. All tests passing. But nobody had
reviewed the code against the *task specification*.

Then planning happened — comparing the handler implementation against the task spec
line-by-line. This revealed the hidden truth: tests confirm behavior, not correctness.

### Planning Revealed Spec-Code Mismatches

**Four mismatches between task spec and actual endpoint behavior:**

| # | Mismatch | Task Spec | Actual Behavior | Why It Exists |
|---|----------|-----------|-----------------|---------------|
| 1 | DELETE success | 204 No Content | 200 OK | Frontend expects 200 |
| 2 | DELETE not found | 404 Not Found | 200 OK (silent) | Frontend expects 200 |
| 3 | GET all empty | `[]` JSON array | `null` JSON | Frontend handles null |
| 4 | Error message | "failed to fetch users" | "failed to expected users" | Cosmetic, no impact |

The tests pass because they confirm the existing behavior. But the spec says something
different. These are mismatches, and planning forces the decision: **Accept them or fix them?**

**Why these mismatches exist:**

The frontend application was built expecting the current endpoint behavior (200 OK for 
DELETE, null for empty lists). These "bugs" are actually the frontend's contract 
expectations. The spec defines what is *technically correct* (REST semantics), but the 
code was written to match frontend needs. This is an accepted trade-off.

**What this means for the review step:**

Planning found 4 mismatches. Now the review must make a conscious decision:

**Option A: Fix the code** (align with spec)
```
Decision: Update endpoints to match REST semantics (204, 404, [])
Impact: Frontend would break (requires coordinated frontend update)
Status: Out of scope for this task
```

**Option B: Accept the mismatch** (documented trade-off)
```
Decision: ✅ ACCEPTED AS-IS
Reason: Frontend integration depends on current behavior.
        Changing endpoints would break frontend (out of scope).
        
Action: 
- Keep endpoints unchanged
- Mark as TECHNICAL DEBT
- Update spec documentation to reflect actual behavior
- Log decision for next coordinated update

This is an accepted trade-off, not hidden bugs.
```

In this case, the review accepts Option B:

```
REVIEW RESULT: ✅ ACCEPTANCE CRITERIA MET (WITH TRADE-OFF)

Found: 4 mismatches between spec and implementation
Decision: ACCEPTED AS-IS — Frontend integration dependency
Reason: Frontend contract expects current endpoint behavior.
        Changing endpoints requires coordinated frontend changes (future scope).
        
Technical Debt Logged:
- [ ] Future task: Align endpoints with REST semantics (204, 404, [])
        Requires: Coordinated frontend + backend update
        
Status: APPROVED — Task complete with documented integration constraint
```

The key: **The review doesn't pretend the mismatch doesn't exist.** It documents the
decision and trade-off explicitly.

**Root causes:**

1. **DELETE → 204**: Handler returns `c.JSON(http.StatusOK, ...)` instead of `c.Status(204)`.
   REST convention: 204 No Content means success, no body.

2. **DELETE → 404**: pgx `Exec()` doesn't error when zero rows match. Must check
   `CommandTag.RowsAffected()`. The handler never does:
   ```go
   // Current (wrong): always returns 200/500, never 404
   _, err := h.Querier.Exec(ctx, "DELETE FROM user_profiles WHERE id=$1", id)
   
   // Needed: check if anything was actually deleted
   tag, err := h.Querier.Exec(ctx, "DELETE FROM user_profiles WHERE id=$1", id)
   if tag.RowsAffected() == 0 {
       c.JSON(http.StatusNotFound, gin.H{"error": "user not found"})
       return
   }
   ```

3. **Empty list null**: Handler starts with `var profiles []models.UserProfile` (nil slice).
   When marshaled to JSON, `nil` becomes `null`. Needs `profiles := []models.UserProfile{}`.

4. **Typo**: `"failed to expected users"` should be `"failed to fetch users"`.

### The Key Insight

**100% code coverage proves tests match implementation. It doesn't prove implementation
matches the spec.**

The model had:
- ✅ Read the code correctly
- ✅ Written tests that accurately describe the code's behavior
- ✅ Achieved 100% coverage

But it had:
- ❌ Not validated against the spec
- ❌ Not caught REST convention violations
- ❌ Not understood that pgx `Exec()` success ≠ rows affected

The *planning* step was what surfaced this. No metric short of "did you compare to the
spec?" would have caught it.

---

## Prompt-Only vs. Orchestrated Comparison

**Prompt-only approach** (without structured workflow):
```
You: "Write unit tests for user service endpoints"
→ Model: [generates test file]
→ Tests: pass at 100%, all green
→ You: "Looks good, ship it"
→ Shipped: Endpoints don't match REST spec
→ Risk: Later developer "fixes" the endpoint, breaks frontend
→ Result: Mismatch exists but is undocumented and invisible
```

**Orchestrated approach** (with Claude Code CLI):
```
Task File     → explicit spec, acceptance criteria, scenarios
              ↓
Plan          → gap analysis: compare spec ↔ code
              → result: 4 mismatches identified
              ↓
Review        → surface the mismatches
              → decide: fix code? accept trade-off? defer?
              → in this case: ACCEPT (frontend integration dependency)
              → document: technical debt log, reason, future scope
              ↓
Shipped       → endpoints work, mismatch is DOCUMENTED
              → future developer reads review, knows NOT to "fix" it
              → prevents well-intentioned breakage
              ↓
Result        → trade-off is explicit and visible, not hidden
```

### What Each Artifact Did

| Artifact | Purpose | What it added |
|----------|---------|--------------|
| **Task file** | SSOT for requirements | Explicit spec: defines what "correct" means |
| **Plan file** | Gap analysis before code | Compares spec ↔ code, surfaces mismatches |
| **Review** | Make conscious decisions | **Forces explicit choice on mismatches:**<br/>- Fix code to match spec?<br/>- Accept mismatch + document why?<br/>- Defer to future task? |
| **Execute** | Per review decision | If "fix": implement changes<br/>If "accept": document tech debt<br/>If "defer": log for backlog |

The review step is the gatekeeper. It doesn't just report findings; it forces a
conscious, documented decision that everyone can see later.

---

## Where the Model Needed Explicit Steering

Three places where the model couldn't infer the right answer without guidance:

**1. The task spec itself as context**
- Without the task file, the model optimizes for "tests pass + coverage high."
- With the task file, the model could ask "does this match the spec?"
- The gap came from needing to compare two sources of truth (code + spec). Prompting
  alone doesn't create that comparison.

**2. pgx idioms and conventions**
- `Exec()` doesn't error when zero rows are deleted. You must check `RowsAffected()`.
- This is pgx-specific (different from other ORMs). The model needed to be told explicitly.
- It couldn't infer this from the code alone (the current code doesn't check this, so
  there's nothing to infer from).

**3. REST conventions and semantics**
- 204 No Content vs. 200 OK for DELETE is a convention, not enforced by Gin.
- The framework would happily return 200; the spec says 204.
- Only the task file made this visible.

---

## What Context Had to Be Provided Manually

These things the model couldn't look up or infer:

1. **The task file itself** — Your spec, your criteria, your scenarios. Had to be provided.
2. **The db.Querier interface design** — Why mocks work, where the boundary is. Had to be
   explained in context.
3. **The mock structure** — How to mock `pgx.Row`, `pgx.Rows`, `CommandTag`. Needed the
   existing patterns shown.
4. **The pgx behavior** — That `Exec()` success doesn't mean rows were affected. Needed
   explicit mention.
5. **REST conventions** — That 204 is standard for DELETE. This is in documentation but
   needs explicit context (or a style guide).

---

## How Planning Changed the Outcome

### Without Planning (Hidden Trade-Off)

```
Task: "Write unit tests for user service"
Tests written: 100% coverage, all passing
Review: (never happens)
Shipped: Endpoints don't match REST spec, but nobody documents why
Risk: Later developer "fixes" the endpoint, breaks frontend, gets paged
```

The mismatch is never surfaced. The decision (accept the trade-off) is never explicit.

### With Planning (Documented Trade-Off)

```
Task file: Explicit acceptance criteria (DELETE → 204, 404, etc.)
         ↓
Plan: Compare spec vs. code → find 4 mismatches
         ↓
Review: Conscious decision required
        Finding: Endpoints don't match REST spec
        Context: Frontend integration depends on current behavior
        Decision: ✅ ACCEPT AS-IS (documented trade-off)
        Action: Log technical debt, note why
         ↓
Shipped: Endpoints work, spec-code mismatch is documented
Result: Future developer reads the review, knows NOT to "fix" it
```

**The critical difference:** Planning and review make the trade-off explicit, not hidden.

**ROI of the planning step**: 
- Surfaces mismatches that could be "fixed" wrongly later
- Documents why endpoints don't match REST semantics (frontend integration)
- Prevents well-intentioned breakage
- Enables conscious, scoped decisions (this task keeps status quo; future task aligns spec)

---

## The Workflow Pattern (Teachable)

What you'd teach a team:

**Before you prompt the model:**
1. Write a task file with spec, scope, scenarios, acceptance criteria.
2. Sync it from Trello (or write manually).

**Before the model codes:**
1. Write a plan: compare spec to existing code (or design), list gaps.
2. Request approval on the plan.

**While the model executes:**
1. Small, focused changes per the plan.
2. No scope creep (the plan is the boundary).

**After the model executes:**
1. Review the code against the spec, not against "does it work."
2. Document findings in a review file.

This is teachable. It doesn't require prompt engineering skills; it requires discipline
(write the spec first) and a comparison step (plan before code).

---

## Files to Reference

- **Task file**: `ai/tasks/task_1_as-a-developer,-i-want-unit-tests-for-us.md`
- **Plan file**: `ai/plans/plan_1_user-service-unit-tests.md` (template for next task)
- **Handlers**: `user-service/internal/handlers/user.go` (4 endpoints, 83 lines)
- **Tests**: `user-service/internal/handlers/user_test.go` (342 lines, 100% coverage)
- **Sync tasks**: Run `/sync-trello` in Claude Code CLI to fetch tasks from your Trello board
- **Methodology**: `ai/AI_METHODOLOGY_SUMMARY.md` (comprehensive workflow guide)

---

## Key Insights for Reflection

**What surprised you:**
- 100% test coverage doesn't mean correct behavior. Tests can confirm an implementation
  that doesn't match the spec. Only planning against the specification surfaces these
  mismatches.
- But "mismatches" aren't always bugs. The endpoints aren't broken; they're intentionally
  different from REST conventions because the frontend depends on their current behavior.
  This is a **documented trade-off**, not a hidden bug.
- The review step forces conscious decisions. Instead of "fix it" or "ignore it," it's
  "accept this trade-off, document why, plan the coordinated fix for later."

**Where the model needed steering:**
- Specification as context: The model optimizes for test passage, not for spec compliance.
  The task file + plan comparison surfaced mismatches.
- Business/integration context: The model didn't know the frontend depends on current
  endpoint behavior. This context changed the decision from "fix the code" to "document
  the trade-off and plan a coordinated fix."

**What context had to be provided manually:**
- The acceptance criteria (the spec itself)
- The frontend integration dependency (why endpoints don't match REST semantics)
- The architectural boundaries (interfaces, mock structure)
- The trade-off decision (accept mismatch now, align in coordinated future task)

**How planning and review changed the outcome:**
- Prompt-only: Tests pass 100%, nobody reviews against spec, ship with undocumented
  spec-code mismatch. Later developer might "fix" it and break the frontend.
- Orchestrated: Plan surfaces mismatch. Review makes explicit decision (accept trade-off,
  document why). Future developer reads the decision and knows NOT to "fix" it.

The review step is not ceremonial. It forces conscious, documented decisions that
prevent well-intentioned breakage later. The mismatch doesn't disappear, but it's
visible and explained.
