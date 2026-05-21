# How a Team Should Run on AI
## Spec-Driven Agentic AI Development & the BMad Method

**Audience:** LFT engineering team  
**Format:** 30-minute onboarding session  
**Last updated:** 2026-05-20

---

## Why We Are Here

AI is no longer just a personal productivity tool. Every developer on the team is already using it — but everyone is using it differently. One developer prompts for architecture. Another prompts for boilerplate. A third uses it to write tests after the fact. There is no shared standard, no shared context, and no consistent quality bar.

This creates a problem that grows with team size: **AI amplifies individual decisions, but it does not align a team**. When each developer's AI session starts cold and ends forgotten, the team accumulates invisible inconsistencies — in architecture, in scope interpretation, in code quality — that surface as expensive rework at integration time.

### What this session covers

This session teaches two complementary things:

1. **Spec-Driven Agentic AI Development** — the general methodology for using Claude Code in a structured, repeatable way. This is the foundation that any team can adopt.
2. **The BMad Method** — a team-level workflow framework built on top of that foundation, adding role-specialized agents, phase gates, and coordination patterns for multi-developer projects.

By the end you should be able to answer:
- What is the difference between "vibe coding with AI" and spec-driven AI development?
- What are the two layers that make AI output consistent and correct?
- What is my role in a BMad workflow?
- What does "done" look like in a BMad story cycle?

---

## Table of Contents

**Part 1 — Spec-Driven Agentic AI Development**
1. [The Problem with Traditional AI Usage](#1-the-problem-with-traditional-ai-usage)
2. [The Two-Layer Solution: Context + Spec](#2-the-two-layer-solution-context--spec)
3. [Claude Code as the Runtime](#3-claude-code-as-the-runtime)
4. [The Task → Plan → Execute → Review Workflow](#4-the-task--plan--execute--review-workflow)
5. [Project Structure for AI-Assisted Development](#5-project-structure-for-ai-assisted-development)

**Part 2 — The BMad Method**
6. [What BMad Adds: Team Coordination](#6-what-bmad-adds-team-coordination)
7. [The Two-Phase Model](#7-the-two-phase-model)
8. [BMad Agents and Tools](#8-bmad-agents-and-tools)
9. [How to Start: BMad in a Real SDLC](#9-how-to-start-bmad-in-a-real-sdlc)
10. [Onboarding as a Developer](#10-onboarding-as-a-developer)
11. [Anti-Patterns to Watch For](#11-anti-patterns-to-watch-for)

---

# PART 1: Spec-Driven Agentic AI Development

---

## 1. The Problem with Traditional AI Usage

Most developers use AI as **smart autocomplete** — ask it to write a function, explain an error, or generate a test. Each session starts cold. There is no shared context between you and a teammate. The AI does not know what you decided last week, and it will happily contradict itself between sessions.

This is called **vibe coding**: the engineer knows roughly what they want, prompts the AI, iterates on vague feedback, and hopes the result is correct. It works for solo experiments. It falls apart at team scale.

| Problem | Vibe Coding | Spec-Driven AI |
|---|---|---|
| **Context loss** | Every session forgets everything | Context carried in documents, not memory |
| **Inconsistent output** | Different engineers get different answers | All AI decisions bounded by the same standards |
| **No "done" definition** | "Does it look right?" | Acceptance criteria define done explicitly |
| **Scope creep** | AI suggests additions; scope grows | Spec defines explicit in/out scope boundary |
| **No audit trail** | You can't explain why a decision was made | Every decision traces from code → spec → requirement |

The fundamental shift:

> **Traditional:** "Hey AI, add caching to the user service."
>
> **Spec-Driven:** "Implement Task 042: Cache user lookups. Goal: reduce DB load. Criteria: 12h expiry, clear on update, 80%+ cache hit rate. Constraints: use existing infrastructure."

The difference is **who carries the requirements**. In traditional usage, requirements live in your head and get lost. In spec-driven AI, they live in a task file — and every AI decision is bounded by that file.

---

## 2. The Two-Layer Solution: Context + Spec

Spec-driven AI development rests on two complementary layers. Neither layer alone is sufficient.

```mermaid
graph TD
    A["<b>CONTEXT LAYER</b><br/>(Session-Level — Stable)<br/><br/>architecture.md<br/>coding_guidelines.md<br/>decisions_log.md<br/>product.md<br/><br/>🎯 HOW we build<br/>Decision Boundary"] -->|"informs every<br/>AI decision"| B["<b>AI Reasoning Loop</b><br/>(Plan → Implement<br/>→ Verify)"]

    C["<b>SPEC LAYER</b><br/>(Per-Task — Variable)<br/><br/>task_NNN.md<br/>Goal + Criteria<br/>Scope + Constraints<br/>Success Metrics<br/><br/>🎯 WHAT to build + DONE<br/>Acceptance Boundary"] -->|"defines what<br/>and done"| B

    style A fill:#e1f5ff,stroke:#01579b,stroke-width:2px,color:#000
    style C fill:#f3e5f5,stroke:#4a148c,stroke-width:2px,color:#000
    style B fill:#fff3e0,stroke:#e65100,stroke-width:2px,color:#000
```

### Layer 1: Context (the "HOW" layer)

The context layer is **stable project knowledge** loaded once per session. It tells the AI how your team builds things.

```
ai/context/
├── product.md           ← What we build, user flows, scope boundaries
├── architecture.md      ← Service map, data model, tech stack, tool contracts
├── coding_guidelines.md ← Language conventions, patterns, error handling
└── decisions_log.md     ← Why we chose each pattern and its consequences
```

When the AI reads these, it knows: which database to use, which error handling pattern to follow, which services exist, which patterns the team has approved. Questions like "Which DB?" or "Which pattern?" are answered by context.

### Layer 2: Spec (the "WHAT + DONE" layer)

The spec layer is a **per-task requirements file** that tells the AI what to build and how to verify it is done.

A well-formed spec has five fields:

| Field | Purpose | Example |
|---|---|---|
| **Goal** | One sentence: what and why | "Cache user lookups to reduce database load" |
| **Acceptance Criteria** | Measurable checkboxes: how we know done | `[ ] Expires after 12h` `[ ] Clears on user update` `[ ] 80%+ cache hit` |
| **Scope** | INCLUDED / EXCLUDED | INCLUDED: cache integration. EXCLUDED: cache pre-warming. |
| **Constraints** | Performance, compatibility, security | "Use existing cache nodes (12 available), no additional cost" |
| **Success Metrics** | Business outcome | "25% more requests/s, DB response time improves 40%" |

A spec without all five fields is a guess. A spec with all five is a **contract with the AI** — it knows HOW to build (from context) AND WHAT to build AND WHEN it is done (from spec).

### Why neither layer alone is enough

| Requirement | Context Only | Spec Only | Context + Spec |
|---|---|---|---|
| AI knows HOW to build | ✅ | ❌ Generic code | ✅ |
| AI knows WHAT to build | ❌ Guesses | ✅ | ✅ |
| AI knows WHEN it's done | ❌ Never certain | ✅ | ✅ |
| Code matches architecture | ✅ | ❌ May diverge | ✅ |
| Review is measurable | ❌ Subjective | ✅ | ✅ |
| Scope creep prevented | ❌ | ✅ | ✅ |

---

## 3. Claude Code as the Runtime

**Claude Code** is an agentic AI CLI that runs in your terminal or IDE. We are proposing it as the primary runtime for spec-driven development at LFT because it is the only tool that supports the full workflow — context loading, MCP integrations, skill invocation, and automated review — out of the box, without bridging gaps manually between tools.

| Capability | What it enables |
|---|---|
| **File system access** | Reads context files and task specs; writes code to the correct paths; updates tracking artifacts — all without copy-pasting between windows |
| **MCP (Model Context Protocol)** | Integration layer connecting the AI to git, GitHub, Jira, Slack, and your filesystem in a structured, repeatable way |
| **Skill invocation** | Slash commands (e.g. `/bmad-dev-story`) loaded automatically from `.claude/skills/` — each carries its own persona and workflow |
| **Shell execution** | Runs test suites, linters, and CI scripts inline — the AI verifies its own work before handing off |
| **Long context** | Handles full task bundles (spec + architecture section + guidelines) without summarization — critical for accuracy |

### How Claude Code compares to alternatives

| Tool | File System | MCP Support | Custom Skills | Best Use |
|---|---|---|---|---|
| **Claude Code** | ✅ Full | ✅ Native | ✅ Native | Primary runtime — all phases |
| **Cursor / Windsurf** | ✅ Via editor | ❌ | ❌ | File editing assistance in Phase 2 |
| **GitHub Copilot** | ⚠️ Limited | ❌ | ❌ | Inline autocomplete only |
| **Aider** | ✅ Via CLI | ❌ | ❌ | Targeted file edits outside the workflow |
| **ChatGPT / Gemini** | ❌ | ❌ | ❌ | Phase 1 planning conversations only |

The reason spec-driven development is built on Claude Code is not model quality — it is **tool integration**. A planning conversation in ChatGPT produces text. The same conversation via Claude Code produces a structured artifact file, stored in the right location, ready for the next step to read. The workflow is closed-loop.

---

## 4. The Task → Plan → Execute → Review Workflow

Every non-trivial task follows this four-phase loop. This is not optional.

```mermaid
graph LR
    P1["<b>PHASE 1</b><br/>WRITE SPEC<br/>5–30 min<br/>👤 Team Lead<br/><br/>task_NNN.md:<br/>Goal · Criteria<br/>Scope · Constraints<br/>Metrics"]

    P2["<b>PHASE 2</b><br/>PLAN<br/>30–45 min<br/>🤖 AI + 👤 review<br/><br/>plan_NNN.md:<br/>File tree · Steps<br/>Test strategy<br/>Risk assessment"]

    P3["<b>PHASE 3</b><br/>IMPLEMENT<br/>1–2 days<br/>🤖 AI + 👤 supervise<br/><br/>Code changes<br/>Tests run<br/>One step at a time"]

    P4["<b>PHASE 4</b><br/>REVIEW<br/>15–30 min<br/>🤖 Automated<br/><br/>review_NNN.md:<br/>Spec criteria met?<br/>Coverage ≥80%?<br/>No breaking changes?"]

    P1 --> P2 --> P3 --> P4

    style P1 fill:#ffe0b2,stroke:#e65100,stroke-width:2px,color:#000
    style P2 fill:#bbdefb,stroke:#0d47a1,stroke-width:2px,color:#000
    style P3 fill:#f8bbd0,stroke:#880e4f,stroke-width:2px,color:#000
    style P4 fill:#d1c4e9,stroke:#311b92,stroke-width:2px,color:#000
```

**Phase 1 — Write the spec.** The team lead or senior engineer writes `ai/tasks/task_NNN_<slug>.md` with all five fields. A vague spec produces vague code. Invest 15–30 minutes here to save hours in revision.

**Phase 2 — Generate a plan.** Ask Claude Code to read the context files and the spec, then produce `ai/plans/plan_NNN_<slug>.md`. The plan maps each acceptance criterion to specific file changes and implementation steps. A human reviews and approves this plan — *no code has been written yet*.

**Phase 3 — Implement.** Claude Code implements one plan step at a time. It runs tests after each step. The engineer supervises against the acceptance criteria. Only files listed in the plan are touched.

**Phase 4 — Review.** Claude Code generates `ai/reviews/review_NNN_<slug>.md` — a checklist verifying every acceptance criterion from the spec, test coverage, no breaking API changes, and no scope violations. Nothing is committed until the review passes.

### The complete audit trail

```
"Why was this built?"    → task file (the spec)
"How was it designed?"   → plan file (strategy derived from spec)
"How was it verified?"   → review file (checked against acceptance criteria)
"What are our standards?"→ context files
```

All four files live in git alongside the code. Any team member — including a new joiner — can trace any decision from the commit back to the original requirement.

---

## 5. Project Structure for AI-Assisted Development

```
your-project/
├── CLAUDE.md                    ← Workflow checklist, context load order, quality gates
├── .claude/
│   ├── settings.json            ← Permissions, model selection, skill paths
│   ├── memory/                  ← Persistent context across sessions
│   └── skills/                  ← BMad skills loaded as slash commands
│
└── ai/
    ├── context/                 ← STABLE: loaded once per session
    │   ├── product.md
    │   ├── architecture.md
    │   ├── coding_guidelines.md
    │   └── decisions_log.md
    ├── prompts/                 ← Reusable AI instructions (planner, reviewer, executor)
    ├── tasks/                   ← Specs: task_NNN_<slug>.md
    ├── plans/                   ← Plans: plan_NNN_<slug>.md
    └── reviews/                 ← Verification: review_NNN_<slug>.md
```

**Getting started:**

```bash
# Install Claude Code
npm install -g @anthropic-ai/claude-code

# Start an interactive session from your project root
claude

# Inside the session — load context, then work
you> Read ai/context/architecture.md and coding_guidelines.md
you> Create a plan for ai/tasks/task_001_add_auth.md using ai/prompts/planner.md
you> Implement step 1 from the plan using ai/prompts/executor.md
you> Run tests
you> Use ai/prompts/reviewer.md to create ai/reviews/review_001_add_auth.md
```

---

# PART 2: The BMad Method

---

## 6. What BMad Adds: Team Coordination

Part 1 described how a *single developer* can use Claude Code with spec-driven discipline. **BMad** (Breakthrough Method for Agile AI-Driven Development) extends this to a *team*.

The additional problems BMad solves:

| Problem | Without BMad (solo spec-driven) | With BMad |
|---|---|---|
| **Who writes the spec?** | Anyone — quality varies | Dedicated agents for each role (PM, Analyst, Architect) |
| **Architecture decisions** | Made ad hoc per task | All architecture decided in a dedicated phase, before any stories |
| **Story breakdown** | Manual, inconsistent granularity | SM agent breaks PRD into sharded, self-contained story bundles |
| **Mixed-seniority teams** | Junior devs still improvise | Every story carries full context; no improvisation needed |
| **Review consistency** | Depends on who is reviewing | Three-layer parallel code review as a mandatory gate |
| **Phase sequencing** | No enforced order | Hard phase gates prevent Phase 2 starting before Phase 1 artifacts are validated |

### Where BMad fits best

- Greenfield products with evolving requirements
- Multi-stakeholder projects needing audit trails
- Mixed-seniority teams where spec carries context
- Projects where scope discipline is critical

### Where it does not fit

- Pure prototypes or discovery spikes
- Emergency hotfixes (use `bmad-quick-dev`)
- Solo weekend projects
- Already-specified, mature backlogs (Phase 4 quality gates still add value)

---

## 7. The Two-Phase Model

BMad splits all work into two phases separated by a hard handoff. The split is about **when decisions are made**.

```mermaid
flowchart TB
    subgraph PHASE1["Phase 1 — Spec-Driven Planning"]
        direction LR
        subgraph RES["1 · Research"]
            analyst("Analyst") --> rr[/"Research Report"/]
        end
        subgraph PLAN["2 · Planning"]
            pm("PM") --> prd[/"PRD"/]
            uxd("UX Designer") --> ux[/"UX Design"/]
        end
        subgraph SOL["3 · Solutioning"]
            arch("Architect") --> arc[/"Architecture"/]
            sm("SM") --> shard[/"Sharded Stories"/]
        end
        RES --> PLAN --> SOL
    end

    handoff{{"📦 Handoff — Stories carry full context"}}

    subgraph PHASE2["Phase 2 — AI-Driven Execution"]
        direction LR
        subgraph SP["4 · Sprint Planning"]
            sm2("SM") --> sprint[/"Sprint Plan"/]
        end
        subgraph IMPL["5 · Implementation"]
            dev("Dev") --> code[/"Code"/]
        end
        subgraph RVQA["6 · Review & QA"]
            cr("Reviewer") --> trace[/"Execution Trace"/]
            qa("QA") --> tests[/"Test Suite"/]
        end
        SP --> IMPL --> RVQA
    end

    PHASE1 --> handoff --> PHASE2

    classDef agent fill:#2d6a4f,stroke:#52b788,color:#fff
    classDef artifact fill:#1d3557,stroke:#457b9d,color:#fff
    classDef handoffNode fill:#7b2d8b,stroke:#c77dff,color:#fff

    class analyst,pm,uxd,arch,sm,sm2,dev,qa,cr agent
    class rr,prd,ux,arc,shard,sprint,code,tests,trace artifact
    class handoff handoffNode
```

### Phase 1 — Spec-Driven Planning

Phase 1 is entirely about making decisions **before any code is written**.

**1 · Research** — The Analyst investigates domain knowledge, technical risks, and open questions. Output: a research report that answers the questions that would otherwise surface as expensive mid-sprint debates.

**2 · Planning** — The PM defines *what* to build: functional requirements, user journeys, and an explicit scope boundary including what is out of scope for MVP. The UX Designer defines interaction patterns before any UI code is written.

**3 · Solutioning** — The Architect decides *how* to build it, documenting each technology choice with rationale. The SM breaks the full spec into sharded stories — small, self-contained implementation units each carrying their own acceptance criteria. A readiness check validates that all artifacts are aligned before Phase 2 begins.

### Phase 2 — AI-Driven Execution

Phase 2 implements what Phase 1 specified. Agents do **not** make architectural decisions — they execute against the spec.

**4 · Sprint Planning** — The SM organises sharded stories into sprints.

**5 · Implementation** — The Dev agent picks up each story shard and writes code. The story bundle carries all context it needs.

**6 · Review & QA** — The Code Reviewer runs three parallel layers: correctness, edge cases, acceptance criteria compliance. The QA agent generates automated tests. No story is marked done until it passes both gates.

### The handoff: sharded story bundles

The handoff node is the **sharded stories**. Each story file is a self-contained bundle:

| Item | Purpose |
|---|---|
| Story spec | What to implement and why |
| Acceptance criteria | Given/When/Then — unambiguous done definition |
| PRD reference | The requirement this story fulfils |
| Architecture reference | The constraints and patterns to follow |

This bundle is what makes Phase 2 agents productive without a human re-briefing them at each session start. The context lives in the file, not in someone's memory.

### SDLC coverage at a glance

| SDLC Stage | BMad Phase | Primary Agent | Output Artifact |
|---|---|---|---|
| Research | Phase 1 | Analyst | Research Report |
| Requirements | Phase 1 | PM | PRD |
| UX / Design | Phase 1 | UX Designer | UX Design |
| Architecture | Phase 1 | Architect | Architecture Doc |
| Story breakdown | Phase 1 | SM | Sharded Stories |
| Sprint execution | Phase 2 | SM | Sprint Plan |
| Implementation | Phase 2 | Dev | Code |
| Review & Testing | Phase 2 | Reviewer + QA | Execution Trace + Test Suite |

---

## 8. BMad Agents and Tools

### Planning agents (Phase 1)

| Agent | BMad name | Role |
|---|---|---|
| **Analyst** | `bmad-agent-analyst` (Mary) | Elicits requirements, researches domain, produces briefs |
| **PM** | `bmad-agent-pm` (John) | Leads PRD creation, defines scope, owns requirements |
| **Architect** | `bmad-agent-architect` | Makes technology decisions, produces architecture docs |
| **UX Designer** | `bmad-agent-ux-designer` (Sally) | Designs interaction patterns and UI specifications |
| **Tech Writer** | `bmad-agent-tech-writer` (Paige) | Writes and validates documentation, generates diagrams |

### Execution agents (Phase 2)

| Agent | BMad skill | Role |
|---|---|---|
| **Dev** | `bmad-dev-story` | Implements stories from spec; owns code quality within the story |
| **QA** | `bmad-qa-generate-e2e-tests` | Generates automated E2E and API tests for implemented features |
| **Code Reviewer** | `bmad-code-review` | Runs parallel adversarial review (correctness, edge cases, acceptance criteria) |

### Utility skills (available anytime)

| Skill | Code | When to use |
|---|---|---|
| `bmad-sprint-planning` | SP | Kick off a sprint from the epics |
| `bmad-sprint-status` | SS | Summarize current sprint state |
| `bmad-correct-course` | CC | Major scope change or course correction needed |
| `bmad-quick-dev` | QQ | Small, well-understood change that doesn't need a full planning cycle |
| `bmad-checkpoint-preview` | CK | Human review of a branch or PR in context |
| `bmad-document-project` | DP | Document an existing (brownfield) codebase |

---

## 9. How to Start: BMad in a Real SDLC

### The four BMad phases

```mermaid
flowchart LR
    subgraph Ph1["Phase 1 — Research"]
        TR["Technical Research"]
    end
    subgraph Ph2["Phase 2 — Planning"]
        direction TB
        PRD["PRD"] --> ARCH["Architecture"] --> UX["UX Design"]
    end
    subgraph Ph3["Phase 3 — Specification"]
        direction TB
        ES["Epics & Stories"] --> IR["Readiness Check"]
    end
    subgraph Ph4["Phase 4 — Implementation"]
        direction TB
        SP["Sprint Planning"] --> DS["Dev Story"] --> CR["Code Review"]
    end

    Ph1 -->|"Checkpoint ✅"| Ph2
    Ph2 -->|"Checkpoint ✅"| Ph3
    Ph3 -->|"Checkpoint ✅"| Ph4

    style Ph1 fill:#E3F2FD,stroke:#1565C0,color:#0D47A1
    style Ph2 fill:#E8F5E9,stroke:#2E7D32,color:#1B5E20
    style Ph3 fill:#FFF3E0,stroke:#E65100,color:#BF360C
    style Ph4 fill:#F3E5F5,stroke:#6A1B9A,color:#4A148C
```

Each phase ends with a **human checkpoint**. No phase is skipped.

---

### Worked example: FieldTime — Field Time & Attendance

**Project:** FieldTime is a field-first mobile SaaS that replaces manual spreadsheet-based time tracking for construction foremen. Foremen record crew hours via a matrix interface (crew members × jobs) on an iPad or smartphone, with full offline capability for job sites without connectivity.

---

**Phase 1 — Research (1–2 days)**

Before any requirement is written, the team researches the key technical unknowns:
- How do we handle offline-first data entry without data loss when connectivity returns?
- How do we isolate each construction company's data in a multi-tenant architecture?
- Which React Native storage library handles 50k+ local records with reliable sync?

**BMad skill:** `bmad-technical-research`

**Output:** Research report recommending WatermelonDB for offline storage (outbox pattern for sync reliability), schema-per-tenant PostgreSQL for multi-tenancy, and the Obytes React Native starter — each with rationale. Decisions that would otherwise surface as costly mid-sprint debates are resolved on Day 1.

---

**Phase 2 — Planning (2–3 days)**

`bmad-create-prd` → 45 functional requirements across 7 areas (authentication, timecard entry, corrections, admin configuration, offline sync, multi-tenancy, HR approval); explicit out-of-scope for MVP (payroll integrations, push notifications)

`bmad-create-architecture` → Technology decisions with rationale:
- React Native (Obytes starter) + Expo Router — field-optimized mobile frontend
- NestJS + TypeORM + PostgreSQL (schema-per-tenant) — backend API
- WatermelonDB — offline-first local storage with built-in sync adapters
- JWT — short-lived access tokens (15 min) + secure refresh tokens (7 days)

`bmad-create-ux-design` → Large touch targets, high-contrast visuals, iPad landscape orientation defined before any UI code is written

---

**Phase 3 — Specification (1–2 days)**

`bmad-create-epics-and-stories` breaks all requirements into sharded stories:

| Epic | Capability | Stories |
|---|---|---|
| Epic 0 | Infrastructure & CI/CD | 4 stories |
| Epic 1 | User Authentication & Access Control | 6 stories |
| Epic 2 | Multi-Tenant Data Isolation | 4 stories |
| Epic 3 | Admin Job & Crew Configuration | 6 stories |
| Epic 4 | Foreman Time Entry — core user value | 6 stories |
| Epic 5 | Offline-First Sync | 5 stories |
| Epic 6 | Timecard Corrections & Audit Trail | 5 stories |
| Epic 7 | HR Timecard Review & Approval | 6 stories |

Each story has **Given/When/Then acceptance criteria**:

> **Story 4-3: One-Tap Clock-In/Clock-Out with Visual Feedback**
>
> *Given* a foreman is on the time entry screen with crew loaded,  
> *When* they tap a crew member's clock-in cell,  
> *Then* the entry saves locally within 1 second, the cell shows a visual confirmation state, and the action queues for server sync without blocking the UI.

`bmad-check-implementation-readiness` validates that PRD, Architecture, and Stories are fully aligned before Phase 4 begins.

---

**Phase 4 — Implementation (ongoing sprints)**

Each developer session follows this loop:

```
bmad-create-story → bmad-dev-story → bmad-code-review → repeat
```

1. `bmad-create-story` prepares the next story with full context
2. `bmad-dev-story` implements it — the Dev agent reads the story bundle and writes code
3. `bmad-code-review` reviews with three parallel layers: correctness, edge cases, acceptance criteria compliance
4. Patch any findings, re-review, then mark done

No story is merged without passing the code review gate.

---

## 10. Onboarding as a Developer

### Week 1 — Shadow on a shard

Do not take ownership of a story immediately. Shadow a senior developer running `bmad-dev-story` on one story. Observe:
- How the story file is loaded into context
- How the Dev agent reads the acceptance criteria
- How code review findings are triaged (Patch / Decision / Defer / Dismiss)
- What a "done" story looks like in the sprint tracker

### Week 2 — Own a shard with a reviewer

Take ownership of a story. A senior developer reviews your story before you mark it done. The most common new-joiner mistake is **treating the Dev agent as a black box** and accepting its output without checking it against the spec.

### The Dev agent is not autonomous

The Dev agent does not decide architecture. It does not expand scope. It does not choose libraries not in the architecture document. Your job as a developer is to:

1. Load the story with full context
2. Supervise the implementation against the acceptance criteria
3. Catch any deviation from the architecture document
4. Triage code review findings — do not dismiss Patch items without understanding them

### Session discipline — the non-negotiable rule

AI agents do not carry memory across sessions. Context lives in your artifacts, not in the conversation.

| Situation | Action |
|---|---|
| Starting a new phase | Always start a **fresh AI agent session** |
| Resuming a story mid-implementation | Load the story file explicitly at session start |
| Architecture question during Dev | Reference the architecture document — do not ask the Dev agent to improvise |
| Scope question during implementation | Reference the PRD — do not let the Dev agent decide scope |

Teams that reuse a session across phase boundaries have reported AI blending assumptions from earlier discussions into new artifacts, and Dev agents making architecture decisions they should not own.

---

## 11. Anti-Patterns to Watch For

### Skipping planning under deadline pressure

> "We don't have time for all this — let's just start coding."

This is the most expensive mistake. Planning phases typically take 3–5 days. Skipping them costs weeks of rework when architectural decisions surface mid-sprint, scope expands unchecked, and junior developers implement ambiguous requirements differently.

**Rule:** Phase 1–3 are not optional under schedule pressure. They are what *removes* schedule pressure.

---

### Writing vague specs

> "Goal: Add caching feature. Criteria: (none)."

A vague spec produces vague code. The AI will fill the gaps with plausible-but-wrong assumptions, requiring 2–3 revision rounds to correct. Invest in the spec's five fields.

**Rule:** No task enters the plan phase without a spec containing all five fields — Goal, Acceptance Criteria, Scope, Constraints, Success Metrics.

---

### Running BMad verbatim without adaptation

BMad is a framework, not a script. A 2-story bugfix does not need a PRD and architecture review. Use `bmad-quick-dev` for small, well-understood work. Reserve the full cycle for new epics and greenfield features.

---

### Treating sharded stories as tickets

A sharded story is not a JIRA ticket. It is a **fully self-contained implementation spec** with embedded architecture context. Do not strip it down to a one-liner. The context is the point — it is what makes the Dev agent produce correct code without a human re-explaining the system.

---

### Letting the Dev agent run unsupervised on architecture

The Dev agent is a skilled implementer, not an architect. If you let it make technology choices not covered in the architecture document, those choices will contradict each other at integration time.

**Rule:** Any approach not in the architecture document requires a human decision — update the architecture document, then continue.

---

### Dismissing code review findings without reading them

The code review produces four categories: **Patch** (must fix), **Decision** (team input needed), **Defer** (log for later), **Dismiss** (noise). Developers under pressure route everything to Dismiss. This defeats the quality gate.

**Rule:** Every Patch item must be understood and fixed. Every Decision item must be resolved by the team.

---

## Quick Reference

### Part 1 — Spec-Driven AI Development

```
Spec template:    Goal · Acceptance Criteria · Scope · Constraints · Success Metrics
Session start:    Load ai/context/*.md (architecture, guidelines, decisions, product)
Task workflow:    write spec → generate plan → implement step-by-step → review
Audit trail:      task_NNN.md → plan_NNN.md → [code] → review_NNN.md
```

### Part 2 — BMad

```
Phase 1     bmad-technical-research → bmad-create-prd → bmad-create-architecture → bmad-create-epics-and-stories
Phase 2     bmad-sprint-planning → bmad-create-story → bmad-dev-story → bmad-code-review → repeat
Anytime     bmad-sprint-status · bmad-correct-course · bmad-quick-dev · bmad-checkpoint-preview
```

For help at any point: `/bmad-help`

---

*Authored by Paige (BMad Technical Writer) · 2026-05-20*
