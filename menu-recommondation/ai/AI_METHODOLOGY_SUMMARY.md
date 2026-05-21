# Claude Code AI Development Methodology
## Generic Framework for Agentic Coding with Claude Code

[← Back to project guide](../../CLAUDE.md)

**Document Version**: 2.0  
**Audience**: Technical Leadership, Engineering Teams, Project Leads  
**Applicability**: Multi-service systems, microservices, monoliths with AI-assisted development

---

## Executive Summary

This document provides a structured approach to using Claude Code (AI-assisted development) in any project. It establishes:
- Standard CLI setup and project initialization
- A repeatable task → plan → execute → review workflow
- Prompt engineering best practices
- Quality gates and review checkpoints
- Guardrails for agentic code development

**Why this matters**: AI-assisted development requires discipline. Without clear workflows and review gates, AI can produce code that passes tests but has architectural debt, inconsistent naming, or hidden assumptions. This methodology prevents those failures.

---

## Part 1: Claude Code CLI Setup & Project Initialization

### Quick Start: Initialize Your Project

#### 1. Prerequisites
- **Version Control**: Git 2.0+
- **Package Managers**: npm, pip, cargo, or equivalent for your language
- **Runtime**: Node.js, Python, Go, Rust, Java, or your project's language(s)
- **IDE**: VS Code (recommended), JetBrains IDE, or terminal-based editor

#### 2. Create Project Structure for AI-Assisted Development

```bash
# Project root
your-project/
├── CLAUDE.md                    # Project-specific instructions for Claude Code
├── .claude/                     # Claude Code configuration (auto-created)
│   ├── settings.json            # Permissions, model selection, aliases
│   ├── keybindings.json         # Keyboard shortcuts
│   └── memory/                  # Persistent context across sessions
├── ai/                          # AI-assisted development artifacts
│   ├── context/                 # Load once per session (stable)
│   │   ├── product.md           # What the product does, user flows
│   │   ├── architecture.md      # Service map, tech stack, data model
│   │   ├── coding_guidelines.md # Language-specific conventions
│   │   └── decisions_log.md     # Architectural decisions + rationale
│   ├── prompts/                 # Reusable AI prompts
│   │   ├── planner.md           # Prompt for writing implementation plans
│   │   ├── executor.md          # Prompt for implementing code changes
│   │   └── reviewer.md          # Prompt for filling in review checklists
│   ├── tasks/                   # Work units: problem statement + acceptance criteria
│   │   └── task_NNN_<slug>.md   # E.g., task_001_add_auth_middleware.md
│   ├── plans/                   # Implementation strategy (written BEFORE coding)
│   │   └── plan_NNN_<slug>.md   # E.g., plan_001_add_auth_middleware.md
│   └── reviews/                 # Post-implementation checklist (filled AFTER coding)
│       └── review_NNN_<slug>.md # E.g., review_001_add_auth_middleware.md
├── src/                         # Your source code
└── [other project files]
```

#### 3. Install Claude CLI

Install Claude Code CLI for terminal-based AI-assisted development:

```bash
# Install Claude CLI (if not already installed)
npm install -g @anthropic-ai/claude-code

# Verify installation
claude --version

# Set your API key (get from https://console.anthropic.com)
export ANTHROPIC_API_KEY=your_api_key_here
```

Or use the official Anthropic installation:
```bash
# Via Homebrew (macOS/Linux)
brew install anthropic-claude

# Via direct download
# Visit: https://claude.ai/download (for desktop CLI)
```

#### 4. Create CLAUDE.md for Your Project

This file contains project-specific instructions for Claude Code (e.g., how to run tests, environment setup, deployment). Example structure:

```markdown
# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Development Setup

### Prerequisites
- [Language version requirements]
- [Required tools or dependencies]

### Local Development
[Commands to set up local environment]

## Running Tests
[Commands to run test suite]

## Project Architecture
[Brief overview of service/module structure]

## Important Rules
- [Project-specific coding rules]
- [Naming conventions]
- [Deployment requirements]
```

### Claude CLI Terminal Usage

#### Starting a Chat Session
```bash
# Navigate to your project
cd /path/to/your-project

# Start an interactive Claude chat session
claude

# Or use a non-interactive command
claude "Read ai/context/architecture.md and summarize the services"

# With file context (Claude reads the file)
claude --file src/main.py "Review this code and suggest improvements"

# Use a specific model
claude --model opus "Complex planning task here"

# Enable verbose output for debugging
claude --verbose "Your command here"
```

#### Configure Settings (Optional)
```bash
# View and edit Claude CLI settings
.claude/settings.json        # Model selection, permissions, aliases
.claude/memory/              # Persistent context across sessions
```

#### Basic Workflow with CLI
```bash
# Load context and start interactive session
claude

# Inside the session:
you> Load ai/context/architecture.md and summarize

claude> [reads file, provides summary]

you> Create a plan for task_001_add_caching.md using ai/prompts/planner.md

claude> [generates ai/plans/plan_001_add_caching.md]

you> Implement Step 1 from the plan

claude> [makes file edits, runs tests, shows output]

you> Run my test suite to verify nothing broke

claude> [executes tests, displays results]

you> Review implementation using ai/prompts/reviewer.md

claude> [generates ai/reviews/review_001_add_caching.md]

you> exit
```

#### Advanced CLI Options
```bash
# Run with custom system prompt
claude --system "You are a security-focused code reviewer" \
  --file src/auth.py "Review for security issues"

# Pipe input from file
cat task_description.md | claude "Create an implementation plan based on this"

# Use in scripts for automation
claude --json --model haiku "Quick analysis task" > output.json

# Continue previous session
claude --history  # Show chat history
claude --resume   # Resume last session
```

---

## Part 2: The Task → Plan → Execute → Review Workflow

This is a **mandatory four-phase process** for all non-trivial tasks (anything requiring >30 minutes of work).

### Phase 1: Task Definition
**Owner**: Product Lead or Senior Engineer  
**File**: `ai/tasks/task_NNN_<slug>.md`  
**Time**: 15–30 minutes

#### Template
```markdown
# Task NNN: <Short Title>

## Goal
[Clear, one-paragraph problem statement]
- What needs to be done?
- Why does it matter?

## Acceptance Criteria
- [ ] Criterion 1 (measurable outcome)
- [ ] Criterion 2 (passes test/review)
- [ ] Criterion 3 (no breaking changes)

## Scope
- What IS included (modules, services)
- What IS NOT included (out of scope)

## Constraints
- Performance requirements
- Backward compatibility
- Security considerations
- Dependency constraints

## Success Metrics
- How will we verify this is done correctly?
```

#### Real Example (Generic)
```markdown
# Task 001: Extract Common Database Query Interface

## Goal
Multiple modules in the codebase have similar database query patterns. 
Extract a common interface so unit tests can mock database calls.

## Acceptance Criteria
- [ ] New interface defined with common methods
- [ ] All modules use interface instead of concrete implementation
- [ ] Unit tests can pass a mock implementation
- [ ] Integration tests still use real database
- [ ] All existing tests pass

## Scope
- INCLUDED: Database access layer
- EXCLUDED: API layer, business logic

## Constraints
- Must not break existing API contracts
- Must remain backward compatible
```

---

### Phase 2: Planning
**Owner**: Claude Code Agent (human-reviewed)  
**File**: `ai/plans/plan_NNN_<slug>.md`  
**Time**: 30–45 minutes  
**Trigger**: Run when task definition is clear

#### How to Request a Plan
In Claude CLI terminal:

```bash
claude

# Inside the interactive session:
you> I need to implement task_001_extract_database_interface.md

Please read:
- ai/context/architecture.md (understand module structure)
- ai/context/coding_guidelines.md (language conventions)
- ai/tasks/task_001_extract_database_interface.md (the goal)

Then create a detailed implementation plan in ai/plans/plan_001_extract_database_interface.md

The plan should include:
- Target file tree (which files change, how)
- Step-by-step implementation (each 1-2 hours of work)
- Testing strategy
- Risk assessment
- Key invariants to preserve

claude> [reads files, generates detailed plan]
```

Or in a single command:
```bash
claude --file ai/tasks/task_001_extract_database_interface.md \
  "Read ai/context/architecture.md and coding_guidelines.md, \
   then create ai/plans/plan_001_extract_database_interface.md"
```

#### Plan Template
```markdown
# Plan NNN: <Task Title>

## Target File Tree
```
src/
├── database/interface.go (NEW)
├── database/queries.go (MODIFIED)
├── handlers/user.go (MODIFIED)
├── handlers/product.go (MODIFIED)
└── tests/mock_db.go (NEW)
```

## Implementation Steps

### Step 1: Define Interface
- **File**: `src/database/interface.go`
- **What**: Create interface with query methods
- **Why**: Abstract database implementation for testability
- **Invariant**: All existing public methods must map to interface

### Step 2: Update Modules to Use Interface
- **File**: `src/handlers/user.go`, `src/handlers/product.go`
- **What**: Dependency inject the interface instead of concrete DB
- **Why**: Allows mock implementation in tests
- **Invariant**: Function signatures remain backward compatible

### Step 3: Create Mock Implementation
- **File**: `src/tests/mock_db.go`
- **What**: Implement interface for testing
- **Why**: Unit tests can verify logic without database
- **Risk**: Mock must stay in sync with interface

## Testing Strategy
- Unit tests: Use mock to test business logic
- Integration tests: Use real database
- Run: `[your test command]` (all pass)

## Risks & Mitigations
| Risk | Mitigation |
|------|-----------|
| Interface too broad | Review design before implementation |
| Existing code breaks | Keep old implementation during migration |
```

#### What Makes a Good Plan?
✅ **Specific**: Each step targets a file and describes exact change  
✅ **Reversible**: If Step 2 fails, Step 1 is still valid  
✅ **Testable**: Includes verification for each step  
✅ **Risk-aware**: Identifies what could break  

❌ **Vague**: "Refactor database layer"  
❌ **Fragile**: Every step depends on everything else  
❌ **Unverifiable**: No way to know when step is done  

---

### Phase 3: Implementation
**Owner**: Claude Code Agent + Human Engineer  
**Duration**: 1–2 days per task  
**Discipline**: Follow the plan; don't improvise

#### How to Implement
In Claude CLI terminal:

```bash
claude

# Inside the interactive session:
you> Now implement step 1 from the plan:
"Define database interface in src/database/interface.go"

Follow these rules:
- Only modify files listed in the plan
- Don't rename existing functions (backward compatibility)
- Add comments explaining design decisions
- After each step, run tests to verify nothing broke

claude> [reads plan, creates interface.go, shows changes]

you> Run tests to verify nothing broke
claude> [executes test command, shows results]

you> Good! Now implement step 2...
```

Or use single commands with context:
```bash
# Implement with file context
claude --file ai/plans/plan_001_extract_database_interface.md \
  "Implement step 1 from this plan. Show me the changes."

# Then verify with tests
claude "Run the test suite to verify the changes"
```

#### Implementation Checklist
- [ ] Read the plan before starting
- [ ] Implement one step at a time
- [ ] Run tests after each step
- [ ] If tests fail, fix the code (not the plan)
- [ ] Commit each step separately
- [ ] Track any scope divergence

#### When to Request a Plan Change
If you discover during implementation:
- The plan is impossible (API changed, dependency missing)
- A step is too large (should be split)
- A new step is needed (uncovered by original plan)

**Action**: Stop, document the issue, request revised plan before continuing.

---

### Phase 4: Review
**Owner**: Claude Code Agent (human-approved)  
**File**: `ai/reviews/review_NNN_<slug>.md`  
**Time**: 15–30 minutes  
**Trigger**: When all implementation steps complete

#### How to Request a Review
In Claude CLI terminal:

```bash
claude

# Inside the interactive session:
you> All steps from plan_001_extract_database_interface.md are complete.

Using ai/prompts/reviewer.md, fill in a review checklist for task_001.

The checklist should verify:
- Each step from the plan was implemented correctly
- No unintended files were modified
- All tests pass (unit + integration)
- No breaking changes to API contracts
- Code follows ai/context/coding_guidelines.md

claude> [reads plan, checks git changes, generates review checklist]
```

Or use a single command:
```bash
claude --file ai/plans/plan_001_extract_database_interface.md \
  --file ai/prompts/reviewer.md \
  "Create a review checklist verifying all implementation steps are complete"
```

#### Review Template
```markdown
# Review NNN: <Task Title>

## Plan Adherence
- [ ] Step 1: Define Interface ✅
- [ ] Step 2: Update Modules ✅
- [ ] Step 3: Create Mock ✅

## Quality Gates
- [ ] All tests pass ✅
  - Run: `[test command]`
  - Result: X tests, 0 failures
- [ ] No unintended file changes ✅
- [ ] Code follows guidelines ✅
- [ ] No breaking API changes ✅

## Scope Adherence
- [ ] Stayed within task scope ✅
- [ ] No scope creep ✅
- [ ] All acceptance criteria met ✅

## Sign-Off
- Implemented by: Claude Code + <engineer>
- Reviewed by: <senior engineer>
- Approved: YES
```

---

## Part 3: Prompt Engineering Best Practices

Quality prompts produce quality plans and code.

### 1. Provide Full Context Upfront

**❌ Bad**
```
Extract the database interface.
```

**✅ Good**
```
I need to extract a database query interface.

Context:
- Read ai/context/architecture.md (understand service boundaries)
- Read ai/context/coding_guidelines.md (naming conventions)
- Read ai/tasks/task_001_extract_db_interface.md (requirements)

Then use ai/prompts/planner.md to create a detailed plan before coding.

Plan must include:
1. Design interface with methods that modules need
2. Refactor modules to use the interface
3. Create mock for testing

Constraints:
- No breaking API changes
- Interface only exposes used methods
- Works with multiple database implementations
```

**Note**: Always reference `ai/prompts/planner.md` when asking for an implementation plan — it provides the template and structure for high-quality plans.

### 2. Be Explicit About Output Format

**❌ Bad**
```
Create a plan.
```

**✅ Good**
```
Using the template at ai/prompts/planner.md, create plan in ai/plans/plan_001_extract_db_interface.md

Include:
- Target file tree (which files, how they change)
- Step-by-step implementation (each ~1 hour)
- Testing strategy for each step
- Risk factors and mitigations
- File paths and line numbers
```

### 3. Specify Decision Criteria

**❌ Bad**
```
Choose a caching pattern.
```

**✅ Good**
```
Decide on caching strategy. Options:
- OPTION A: In-memory cache (simple, fast)
- OPTION B: Distributed cache (shared across instances)
- OPTION C: Database-backed cache (persistent)

Choose based on:
1. Performance requirements (latency, throughput)
2. Scalability needs (how many instances?)
3. Data freshness requirements

Recommend and explain your choice.
```

### 4. Use Negative Examples

**❌ Bad**
```
Write a good function.
```

**✅ Good**
```
Write a function that:
✅ Has clear name explaining purpose
✅ Handles errors explicitly
✅ Has single responsibility

Avoid:
❌ Generic names (Process, Handle, Do)
❌ Silent failures (no exceptions swallowed)
❌ Side effects (no global state modification)
❌ Large functions (keep under 15 lines)

Reference ai/context/coding_guidelines.md
```

### 5. Provide Examples

**❌ Bad**
```
Write tests for the interface.
```

**✅ Good**
```
Write unit tests for the database interface.

Example structure:
1. Create a mock implementation
2. Call the function with mock
3. Assert result matches expected
4. Verify mock was called correctly

Pattern:
\`\`\`
func TestFetchUser(t *testing.T) {
    mock := &MockDB{ /* setup */ }
    result := handler.FetchUser(mock, id)
    assert(result == expected)
}
\`\`\`
```

### 6. Define Success Criteria

**❌ Bad**
```
Fix the bug.
```

**✅ Good**
```
Fix the performance bug where search times out on large datasets.

Success criteria:
- [ ] Search completes in <100ms for 10,000 items
- [ ] Uses appropriate indexing strategy
- [ ] Returns ranked results
- [ ] All existing tests pass
- [ ] No new dependencies

Measure with: [command to verify]
```

### Example: Complete Planning Prompt

**Via CLI Terminal:**
```bash
claude

you> I want to add JWT-based authentication to the API.

Read these context files:
- ai/context/architecture.md
- ai/context/coding_guidelines.md
- ai/tasks/task_002_add_jwt_auth.md

Then use ai/prompts/planner.md to create ai/plans/plan_002_add_jwt_auth.md

Plan must include:
1. Target file tree (new files, modified files)
2. Step-by-step implementation (each independently testable)
3. Testing strategy (unit + integration + security)
4. Risk assessment (token expiration, key rotation, CORS)
5. Backward compatibility plan

Constraints:
- No breaking changes to existing endpoints
- Token expiration: 1 hour
- Refresh tokens supported
- No external auth services (local validation only)

Decision points:
- Should auth be middleware or per-handler? (Recommend: Middleware)
- Should tokens be stored in database? (Recommend: Optional)

claude> [reads context files, generates comprehensive plan]
```

**Via Single Command:**
```bash
claude --file ai/context/architecture.md \
  --file ai/context/coding_guidelines.md \
  --file ai/tasks/task_002_add_jwt_auth.md \
  --file ai/prompts/planner.md \
  "Create a detailed implementation plan for JWT authentication that includes: target file tree, step-by-step implementation, testing strategy, risk assessment, and backward compatibility plan"
```

### Implementation Using Executor Prompt

Once the plan is approved, use `ai/prompts/executor.md` for each implementation step:

**Via CLI Terminal:**
```bash
claude

you> Now implement step 1 from ai/plans/plan_002_add_jwt_auth.md:
"Create JWT middleware in src/middleware/auth.go"

Use ai/prompts/executor.md to guide the implementation.
Follow these rules:
- Only modify files listed in the plan
- Don't refactor beyond step scope
- Run tests after completion

claude> [reads plan, executor prompt, creates auth.go, runs tests]

you> Implement step 2: Add JWT validation endpoints
claude> [implements step 2, runs tests]

you> All steps complete. Use ai/prompts/reviewer.md to create review_002_add_jwt_auth.md
claude> [generates review checklist]
```

**Or via Single Commands (step-by-step):**
```bash
# Implement step 1
claude --file ai/plans/plan_002_add_jwt_auth.md \
  --file ai/prompts/executor.md \
  "Implement step 1 from this plan. Show the changes made."

# Implement step 2
claude --file ai/plans/plan_002_add_jwt_auth.md \
  --file ai/prompts/executor.md \
  "Implement step 2 from this plan. Run tests after."
```

---

## Part 4: Concerns When Using Claude Code & Review Checkpoints

Claude Code is powerful but has blind spots. Here are key concerns and where to check.

### Concern 1: Incomplete Test Coverage

**Problem**: AI generates code that passes existing tests but has untested edge cases.

**Symptoms**:
- New function has no tests
- Only happy path tested, not error cases
- Test coverage shows gaps in new code

**Where to Check**:
```bash
# Run with coverage reporting
[your coverage command]
# Should show 100% for new code
```

**Review Gate**:
- [ ] All new functions have tests
- [ ] Error paths tested (not just success)
- [ ] Edge cases covered (empty input, null, large data)
- [ ] Coverage >90% for new code

---

### Concern 2: Breaking API Changes

**Problem**: AI modifies request/response schemas without deprecation, breaking clients.

**Symptoms**:
- Request field renamed
- Response field removed
- Status code changed

**Where to Check**:
```bash
# View changes to API handlers
git diff HEAD^ src/handlers/ | grep -E "json:|Status|return"
```

**Review Gate**:
- [ ] No schema changes without migration plan
- [ ] No field removals (mark deprecated first)
- [ ] Status codes unchanged
- [ ] Old endpoints still work

---

### Concern 3: Database Schema Mismatches

**Problem**: Code references database fields that don't exist in schema.

**Symptoms**:
- Code references column that hasn't been migrated
- Query assumes field type is JSON, but schema says string
- New feature assumes embedding dimension changed, but migration not run

**Where to Check**:
```bash
# View schema for referenced tables
[database schema inspection command]

# Check migration status
[your migration status command]
```

**Review Gate**:
- [ ] All referenced columns exist in schema
- [ ] Data types match code expectations
- [ ] Migrations committed and documented
- [ ] Seed/migration scripts updated

---

### Concern 4: Non-Deterministic Behavior (Agents)

**Problem**: Agent-based code (tool-calling loops) behaves differently on identical inputs.

**Symptoms**:
- Same input produces different tool sequences
- Test passes once, fails next time (flaky)
- Agent hits iteration limit on some queries but not others

**Where to Check**:
```bash
# Run agent multiple times with same input
# Compare outputs — if sequences differ, it's non-deterministic

# Check LLM temperature setting
# temperature=0 → deterministic
# temperature>0 → random
```

**Review Gate**:
- [ ] Agent decisions logged
- [ ] temperature=0 for deterministic behavior
- [ ] max_iterations set appropriately (not unbounded)
- [ ] Flaky tests identified and fixed

---

### Concern 5: Service Coordination Failures

**Problem**: Code calls dependent services but doesn't handle timeout/failure gracefully.

**Symptoms**:
- Service down → API hangs (no timeout)
- Dependent service fails → entire operation fails (no fallback)
- No error logging when services fail

**Where to Check**:
```bash
# Search for timeout configuration
grep -r "timeout" src/

# Test with a service down
# Verify it returns error quickly (not hangs)
```

**Review Gate**:
- [ ] HTTP calls have explicit timeout (5–10 seconds)
- [ ] Timeouts logged with context
- [ ] Fallback behavior defined
- [ ] Circuit breaker pattern used (don't retry immediately)

---

### Concern 6: Untracked Dependencies

**Problem**: Code imports new library but dependency not added to package manager.

**Symptoms**:
- Code imports `pandas` but `requirements.txt` missing
- Uses `lodash` but `package.json` not updated
- Depends on new Go package but `go.mod` not committed

**Where to Check**:
```bash
# Check imports match dependencies
grep -r "^import\|^from\|require(" src/ | \
  [compare with your package manager file]

# Verify package manager
[install/verify commands for your language]
```

**Review Gate**:
- [ ] All imports in dependency files
- [ ] Dependencies pinned (not floating versions)
- [ ] No `TODO` or comments hiding issues
- [ ] License compatibility checked (if using new library)

---

### Concern 7: Naming Inconsistencies

**Problem**: Code uses different naming conventions across the project.

**Symptoms**:
- Go uses `GetUser`, Python uses `get_user`, inconsistent
- Variables: `menuItem` in one place, `menu_item` elsewhere
- API endpoints: `/api/v1/users` vs `/api/v1/users/` (inconsistent slashes)

**Where to Check**:
```bash
# Check naming consistency
grep -r "def get_\|def list_\|def fetch_" src/ | head -10
grep -r "func Get\|func List\|func Fetch" src/ | head -10

# Are patterns consistent?
```

**Review Gate**:
- [ ] Language conventions followed (Go PascalCase, Python snake_case, etc.)
- [ ] API endpoints consistent
- [ ] Database columns consistent
- [ ] See ai/context/coding_guidelines.md

---

### Concern 8: Logging & Observability Gaps

**Problem**: New code has no logging, making debugging impossible.

**Symptoms**:
- Function never logs; fails silently in production
- No context in error messages
- Can't trace operation across services

**Where to Check**:
```bash
# Count logging statements in new code
grep -c "log\|logger" src/new_file.py
# Should have multiple log statements
```

**Review Gate**:
- [ ] Error cases have error-level logs
- [ ] API calls logged (which endpoint, method)
- [ ] Decisions logged (which option chosen, why)
- [ ] Request ID propagated (for tracing)

---

### Concern 9: Configuration & Hardcoding

**Problem**: Values hardcoded instead of read from environment.

**Symptoms**:
- Timeout hardcoded to 5 seconds (can't adjust)
- API endpoint hardcoded as `localhost:8000` (won't work in prod)
- Feature flag hardcoded to `true`

**Where to Check**:
```bash
# Find hardcoded values that should be configurable
grep -r "localhost\|8080\|timeout.*5\|DEBUG.*true" src/ \
  --exclude-dir=tests
```

**Review Gate**:
- [ ] No hardcoded port numbers
- [ ] No hardcoded service URLs
- [ ] No hardcoded timeouts
- [ ] Feature flags configurable
- [ ] Configuration externalized

---

### Concern 10: Performance Regressions

**Problem**: Code works correctly but is much slower than needed.

**Symptoms**:
- N+1 queries (loop makes separate DB call each iteration)
- Unnecessary copying (full array copied when slice works)
- Unbounded loops (fetches entire dataset, no pagination)

**Where to Check**:
```bash
# Measure before/after
[your performance measurement command]

# Check for loops + database calls
grep -B5 -A5 "for.*range\|for.*in" src/ | \
  grep -E "database|query|fetch"
# If yes, might be N+1 problem
```

**Review Gate**:
- [ ] No N+1 queries (batch fetch instead of loop)
- [ ] Pagination for large result sets
- [ ] Response times reasonable
- [ ] No memory leaks

---

## Part 5: Best Practices for Agentic Code Development

Agents (tool-calling loops) behave differently than traditional code. Here are proven practices.

### Practice 1: Use Structured Prompts + Few-Shot Examples

**Problem**: Agent tool-calling is non-deterministic without examples.

**Solution**: Provide few-shot examples in system prompt.

```
❌ Bad: Vague prompt
"You are an assistant. Recommend items based on user query."

✅ Good: Structured with examples
"You are a recommendation assistant.

Available Tools:
- search_items(query)
- filter_items(criteria)
- get_details(item_id)

Examples:
Query: "Something vegetarian and light"
Thought: User wants vegetarian AND light items
Action: filter_items(dietary="vegetarian") → search_items("light")

Your turn: <user_query>
..."
```

### Practice 2: Log Every Agent Step

**Problem**: When agent fails, you don't know which tool succeeded/failed.

**Solution**: Log before and after each tool call.

```
✅ Correct:
for step in range(max_iterations):
    log(f"step_{step}: planning")
    action = agent.plan()
    log(f"step_{step}: action={action}")
    
    result = executor.run(action)
    log(f"step_{step}: result={result}")
    
    if result.error:
        log(f"step_{step}: tool failed with {error}")
        break

❌ Wrong:
for step in range(max_iterations):
    action = agent.plan()
    result = executor.run(action)
# No logging!
```

### Practice 3: Define Tool Success/Failure Explicitly

**Problem**: Agent doesn't know when tool failed, retries bad action.

**Solution**: Every tool returns `{success: bool, data: ..., error: string}`.

```
✅ Correct:
def search_items(query):
    try:
        items = db.search(query)
        return {
            "success": True,
            "data": items,
            "error": None,
        }
    except TimeoutError as e:
        return {
            "success": False,
            "data": None,
            "error": f"Timeout: {e}",
        }

❌ Wrong:
def search_items(query):
    items = db.search(query)
    return items  # What if empty? Success or failure?
```

### Practice 4: Set Appropriate Max Iterations

**Problem**: Agent spins in infinite loop, wastes tokens.

**Solution**: Set max_iterations based on task complexity.

```
✅ Correct:
if len(query) < 5:
    max_iterations = 3  # Simple query
elif num_restrictions > 3:
    max_iterations = 5  # Complex query
else:
    max_iterations = 8  # Very complex

agent.run(query, max_iterations=max_iterations)

❌ Wrong:
agent.run(query, max_iterations=100)  # Way too high
```

### Practice 5: Implement Fallbacks for Critical Tools

**Problem**: If primary tool fails, entire operation fails.

**Solution**: Chain tools, use fallback strategies.

```
✅ Correct:
items = search_items(query)  # Primary
if not items:
    items = filter_items(profile)  # Fallback 1
if not items:
    items = get_popular()  # Fallback 2
return items or []

❌ Wrong:
items = search_items(query)
return items  # If search fails, user gets nothing
```

### Practice 6: Validate Tool Inputs Before Calling

**Problem**: Tool receives malformed input (missing field, wrong type), fails.

**Solution**: Validate and sanitize inputs.

```
✅ Correct:
def filter_items(restrictions=None, max_price=None):
    if restrictions is None:
        restrictions = []
    if max_price and max_price < 0:
        max_price = None
    return db.filter(restrictions, max_price)

❌ Wrong:
def filter_items(restrictions, max_price):
    return db.filter(restrictions, max_price)  # Crashes if None
```

### Practice 7: Summarize Tool Results for Agent

**Problem**: Tool returns large dataset, agent wastes tokens.

**Solution**: Return summary, agent can ask for details.

```
✅ Correct:
def search_items(query, limit=5):
    all_items = db.search(query)
    top_items = all_items[:limit]
    return {
        "count": len(all_items),
        "summary": f"Found {len(all_items)}, showing top {len(top_items)}",
        "items": [
            {"id": item.id, "name": item.name, "price": item.price}
            for item in top_items
        ],
    }

❌ Wrong:
def search_items(query):
    return db.search(query)  # Returns 1000 items, agent has to parse all
```

### Practice 8: Set Tool-Calling Temperature = 0

**Problem**: Agent randomly chooses tools, non-deterministic.

**Solution**: Use temperature=0 for deterministic behavior.

```
✅ Correct:
llm = LLM(model="...", temperature=0)  # Deterministic

❌ Wrong:
llm = LLM(model="...", temperature=0.7)  # Random choices
```

### Practice 9: Write Tests for Agent Scenarios

**Problem**: Agent works in demo, fails in production on edge cases.

**Solution**: Test with realistic scenarios.

```
✅ Correct:
def test_agent_handles_no_results():
    result = agent.recommend("impossible query")
    assert result.error is None  # Graceful, not exception
    assert result.items == []

def test_agent_respects_constraints():
    result = agent.recommend(query, constraints)
    for item in result.items:
        assert item_satisfies(item, constraints)

def test_agent_handles_timeout():
    with mock.patch("search", side_effect=TimeoutError):
        result = agent.recommend(query)
    assert result.items  # Fallback worked
    assert result.fallback_used

❌ Wrong:
def test_agent():
    result = agent.recommend("pasta")
    assert result is not None
```

### Practice 10: Monitor Agent Execution Metrics

**Problem**: Can't tell if agent is behaving normally or stuck.

**Solution**: Hook every tool call to metrics/alerting.

```
✅ Correct:
def execute_tool(tool_name, args):
    start = time.time()
    try:
        result = tools[tool_name](**args)
        metrics.record("tool.success", {
            "tool": tool_name,
            "duration_ms": time.time() - start,
        })
        return result
    except Exception as e:
        metrics.record("tool.failure", {
            "tool": tool_name,
            "error": type(e).__name__,
        })
        raise

# Alert on:
# - tool.failure spike
# - tool.duration > 10s
# - iterations == max_iterations
```

---

## Part 6: Quality Gates Checklist

Use this before considering a task complete.

### Code Quality
- [ ] All new functions have unit tests (>80% coverage)
- [ ] No debugging code left (`console.log`, `print`, debug comments)
- [ ] Code follows coding_guidelines.md
- [ ] Variable names are clear and consistent

### Testing
- [ ] All tests pass
- [ ] Integration tests pass (with real dependencies)
- [ ] No tests skipped/marked xfail without justification
- [ ] Error cases tested (not just happy path)

### Backward Compatibility
- [ ] No API schema changes (or proper deprecation)
- [ ] No function signature changes that break usage
- [ ] Database migrations documented
- [ ] Old endpoints still work

### Performance
- [ ] No N+1 queries
- [ ] Response times reasonable
- [ ] No memory leaks
- [ ] Pagination used for large result sets

### Operations
- [ ] External service calls have timeout
- [ ] Errors logged with context
- [ ] Configuration externalized (env vars, not hardcoded)
- [ ] New dependencies documented

### Agent-Specific
- [ ] Tool-calling logged (see which tools called)
- [ ] Tool inputs validated
- [ ] Tool outputs summarized (not raw dumps)
- [ ] Fallbacks implemented for critical tools
- [ ] max_iterations appropriate for task

### Security
- [ ] No credentials in code
- [ ] Queries use parameterized statements
- [ ] User input validated
- [ ] API keys not logged

---

## Part 7: Real-World Example: Complete Task Workflow

### Task: Add Filtering Feature

**Step 1: Define Task** (5 min)

File: `ai/tasks/task_003_add_filtering.md`

```markdown
# Task 003: Add Filtering by Category

## Goal
Users should filter items by category via new API endpoint.

## Acceptance Criteria
- [ ] New endpoint: GET /api/v1/items?category=electronics
- [ ] Returns items in category, sorted by name
- [ ] Handles invalid category (returns 400)
- [ ] No breaking changes to existing endpoints
- [ ] All tests pass

## Constraints
- Response time: <100ms
- No schema changes (category already exists)
```

**Step 2: Generate Plan** (30 min)

```bash
claude

you> Read task_003 and architecture.md. Use planner.md to create plan_003_add_filtering.md
claude> [generates plan with steps]
```

AI generates plan with steps:
1. Add filter query method
2. Add HTTP endpoint
3. Write tests
4. Verify integration tests pass

**Step 3: Implement** (1–2 hours)

```bash
you> Implement Step 1: Add filter query method
Use ai/prompts/executor.md to guide the implementation.
Only modify files listed in the plan, run tests after.
claude> [edits files, runs tests] ✅

you> Implement Step 2: Add HTTP endpoint
Use ai/prompts/executor.md.
claude> [edits files, runs tests] ✅

you> Implement Step 3: Write tests
Use ai/prompts/executor.md.
claude> [adds tests, runs all tests] ✅
```

**Step 4: Review** (15 min)

```bash
you> Use reviewer.md to fill in review_003_add_filtering.md
claude> [verifies steps complete, tests pass, no unintended changes]
```

**Step 5: Commit & Close**

```bash
git add ai/tasks/task_003*.md ai/plans/plan_003*.md ai/reviews/review_003*.md
git commit -m "Task 003: Add category filtering"
git push
```

---

## Part 8: Summary & Quick Reference

### Key Principles
1. **Always write a plan before coding** — prevents surprises
2. **Review before committing** — catches unintended changes
3. **Test edge cases, not just happy path** — reveals brittleness
4. **Log everything agents do** — required for debugging
5. **Validate at system boundaries** — user input, external APIs

### Workflow with Claude CLI
```bash
# Step 1: Create task definition
cat > ai/tasks/task_NNN_<slug>.md << 'EOF'
# Task NNN: <Title>
## Goal
...
EOF

# Step 2: Start Claude CLI session
claude

# Inside CLI:
you> Read ai/tasks/task_NNN_<slug>.md and ai/context/architecture.md
you> Create implementation plan using ai/prompts/planner.md
you> [reviews plan, makes edits as needed]

you> Implement step 1 from the plan using ai/prompts/executor.md
you> Run tests
you> Implement step 2 using ai/prompts/executor.md
you> Run tests
...

you> Review implementation using ai/prompts/reviewer.md
you> exit

# Step 3: Commit all artifacts
git add ai/tasks/task_NNN* ai/plans/plan_NNN* ai/reviews/review_NNN*
git commit -m "Task NNN: <description>"
```

### Complete Workflow Timeline
```
Task Definition (5 min)
         ↓
  $ claude (start session)
         ↓
  Plan Creation (30 min)
         ↓
  Implementation (1–2 days)
  - One step at a time
  - Test after each step
         ↓
  Review (15 min)
         ↓
  $ exit (end session)
         ↓
  Commit & Close
```

### File Structure
```
ai/context/     ← Load once per session (stable)
ai/prompts/     ← Reusable AI instructions
ai/tasks/       ← What needs to be done (per task)
ai/plans/       ← How to do it (per task)
ai/reviews/     ← Did we do it right? (per task)
```

### Claude CLI Quick Reference

#### Common Commands
```bash
# Start interactive session
claude

# Single command with context
claude "Your task description here"

# Include file context
claude --file src/main.py "Review this code"

# Multiple files
claude --file task.md --file architecture.md "Create a plan"

# Use specific model
claude --model opus "Complex task"
claude --model haiku "Quick task"

# Get JSON output (for scripting)
claude --json "Parse this JSON" < data.json

# Show chat history
claude --history

# Resume previous session
claude --resume

# Verbose output for debugging
claude --verbose "Debug this"
```

#### Typical Session Flow
```bash
# Start session
$ claude

# Load context files
you> Read ai/context/architecture.md and coding_guidelines.md

# Create plan
you> Using ai/prompts/planner.md, create ai/plans/plan_001_<task>.md for task_001_<task>.md

# Implement step-by-step (using executor prompt)
you> Implement step 1 from plan_001 using ai/prompts/executor.md
you> Run tests
you> Implement step 2 using ai/prompts/executor.md
you> Run tests
...

# Review implementation
you> Use ai/prompts/reviewer.md to create review_001_<task>.md

# Exit session
you> exit

# Commit artifacts
$ git add ai/tasks/task_001* ai/plans/plan_001* ai/reviews/review_001*
$ git commit -m "Task 001: <description>"
```

#### Essential Terminal Commands

**Version Control (Git)**
```bash
# Check git status before starting
git status

# View recent commits
git log --oneline -10

# Create a feature branch
git checkout -b feature/task-001-add-auth

# Stage Claude-generated files
git add ai/tasks/task_001* ai/plans/plan_001* ai/reviews/review_001*

# Commit with task reference
git commit -m "Task 001: Add JWT authentication

- Implemented JWT middleware
- Added token refresh endpoint
- Updated all tests to pass
- Zero breaking changes

See ai/reviews/review_001_add_jwt_auth.md"

# Push to remote
git push origin feature/task-001-add-auth

# View changes before commit
git diff HEAD
```

**Testing & Validation**
```bash
# Run all tests
[your-test-command]  # e.g., pytest tests/, npm test, go test ./...

# Run tests with coverage
[your-coverage-command]  # e.g., pytest --cov=src tests/

# Run specific test file
[run-specific-test-command]  # e.g., pytest tests/test_auth.py

# Run tests in watch mode (during development)
[watch-test-command]  # e.g., pytest-watch tests/
```

**Code Quality**
```bash
# Lint code
[your-lint-command]  # e.g., eslint src/, pylint src/, golangci-lint run

# Format code
[your-format-command]  # e.g., black src/, prettier --write src/, gofmt -s ./...

# Type checking (if applicable)
[your-type-check]  # e.g., mypy src/, tsc --noEmit
```

**Project Setup & Dependencies**
```bash
# Install dependencies
[your-install-command]  # e.g., npm install, pip install -r requirements.txt, go mod download

# Update dependencies
[your-update-command]  # e.g., npm update, pip install --upgrade -r requirements.txt

# Check for security vulnerabilities
[your-security-check]  # e.g., npm audit, safety check, go list -json -m all
```

**Local Development**
```bash
# Start local environment
[your-start-command]  # e.g., npm start, python main.py, go run ./cmd/api/main.go

# Build for production
[your-build-command]  # e.g., npm run build, python -m build, go build ./...

# View logs (if running services)
[your-log-command]  # e.g., docker compose logs -f, tail -f app.log
```

**Review & Quality Assurance**
```bash
# Before committing - run full test suite
[your-test-command]

# Before committing - run linter
[your-lint-command]

# Before pushing - check git log
git log origin/main..HEAD

# Before merging - ensure tests pass
[your-test-command]
```

### Pre-Planning Checklist
- [ ] Task file written (goal + acceptance criteria)
- [ ] Context files up-to-date
- [ ] Scope is clear (in/out)

### Pre-Implementation Checklist
- [ ] Plan reviewed and approved
- [ ] No conflicting work in progress

### Pre-Commit Checklist
- [ ] All tests pass
- [ ] Review completed
- [ ] No accidental changes
- [ ] Commit message references task number

---

**Document End**  
**Applicability**: All project types using Claude Code for AI-assisted development  
**Version**: 2.0 | Last Updated: 2026
