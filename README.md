# AI Agentic Workflow

A hands-on showcase of **spec-driven AI agentic development using Claude Code** and the **BMad Method** — a structured, team-oriented workflow where Claude Code acts as a full AI development team (analyst, architect, UX designer, developer) and drives each phase from discovery through working, production-quality code.

This repository contains two real projects built entirely through this methodology. Both demonstrate that AI-assisted development only produces consistent, high-quality output when it is grounded in written specifications — not when it is prompted ad hoc.

---

## Table of Contents

- [What Is Spec-Driven AI Agentic Development?](#what-is-spec-driven-ai-agentic-development)
- [What Is the BMad Method?](#what-is-the-bmad-method)
- [How Claude Code Is Used](#how-claude-code-is-used)
- [Repository Map](#repository-map)
- [Newcomer Guide — Where to Start](#newcomer-guide--where-to-start)
- [Project 1 — Menu Recommendation System](#project-1--menu-recommendation-system)
  - [What It Is](#what-it-is)
  - [Quick Start](#quick-start)
  - [Document Map](#document-map)
  - [Tech Stack Docs](#tech-stack-docs)
- [Project 2 — Field Time & Attendance (FieldTime)](#project-2--field-time--attendance-fieldtime)
  - [What It Is](#what-it-is-1)
  - [Quick Start](#quick-start-1)
  - [Document Map](#document-map-1)
  - [Tech Stack Docs](#tech-stack-docs-1)
  - [Story Implementation Index](#story-implementation-index)
- [Prerequisites](#prerequisites)
- [Further Reading](#further-reading)

---

## What Is Spec-Driven AI Agentic Development?

Traditional AI usage in development is reactive: a developer writes a prompt, gets some code, tweaks it, repeats. The AI has no persistent context, no agreed constraints, and no quality bar. Every session starts cold.

**Spec-driven AI agentic development** inverts this. The human writes the specification first — product requirements, architecture decisions, UX patterns, acceptance criteria — and the AI implements *against* that spec. Claude Code then becomes a reliable execution engine rather than an unpredictable code generator.

The two layers that make this work:

| Layer | What it is | Where it lives |
|-------|-----------|----------------|
| **Context** | Persistent project knowledge the AI loads at session start — product decisions, architecture, coding conventions, agent patterns | `ai/context/` or `_bmad-output/planning-artifacts/` |
| **Spec** | Per-task implementation brief — acceptance criteria, code patterns, test requirements | `ai/tasks/` or `_bmad-output/implementation-artifacts/` |

Without context, the AI drifts. Without a spec, it over-engineers or misses scope. Together they produce output a team can trust.

**Key docs:**

| Resource | What it covers |
|----------|---------------|
| [Claude Code Overview](https://code.claude.com/docs/en/overview) | What Claude Code is and how it fits into a development workflow |
| [Anthropic Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) | How to write specifications and prompts that produce reliable AI output |
| [Claude Code CLAUDE.md Reference](https://code.claude.com/docs/en/core-concepts/memory) | How persistent memory and context files work in Claude Code |

---

## What Is the BMad Method?

BMad (Breakthrough Method for Agentic Development) is a team-level framework built on top of spec-driven development — see [docs.bmad-method.org](https://docs.bmad-method.org/) and [bmadcode.com](https://www.bmadcode.com/) for the full methodology documentation. It adds:

- **Role-specialized AI agents** — distinct personas for analyst (Mary), architect (Winston), UX designer (Sally), and developer (Amelia), each with their own system prompt and scope
- **Phase gates** — hard checkpoints between discovery, planning, specification, and implementation that prevent context bleed and scope creep
- **Fresh session discipline** — each phase starts in a new Claude Code session, with only the relevant artifacts loaded as context
- **Artifact trail** — every phase produces durable, committed documents that the next phase reads, creating a chain of decisions from user research to merged code

```
Phase 1 — Research & Discovery
  Domain · market · technical research
  ↓ fresh session

Phase 2 — Planning & Design
  Product Brief → PRD → UX Design Specification → Architecture Decision Document
  ↓ fresh session

Phase 3 — Solutioning & Specification
  Epics & Stories → Implementation Readiness → Sprint Planning
  ↓ fresh session per story

Phase 4 — Implementation
  Load story spec → implement → test → AI code review → commit artifacts
```

**The critical rule:** each phase starts in a fresh Claude Code session. Loading only the artifacts from the previous phase keeps the context window focused and prevents earlier decisions from contaminating later ones. See the [session management guide](field-time-and-attendance/docs/BMAD_Workflow_Session_Management_Guide.md) for when to break and when to continue.

**Key docs:**

| Resource | What it covers |
|----------|---------------|
| [BMad Method Documentation](https://docs.bmad-method.org/) | Full BMad reference — agent personas, phase workflows, and skill library |
| [BMad Code Community](https://www.bmadcode.com/) | Templates, real-world examples, and guides for agentic development teams |

---

## How Claude Code Is Used

Both projects in this repo use **[Claude Code](https://code.claude.com/docs/en/overview)** (the Anthropic CLI) as the primary development runtime. Key patterns:

- **`CLAUDE.md`** — loaded automatically at session start; defines project commands, architecture overview, and non-obvious rules for the AI
- **Context files** — loaded explicitly at the start of each phase session to give Claude the persistent knowledge it needs
- **Skills / slash commands** — custom Claude Code skills (e.g. `/sync-trello`, `/dev-story`) encapsulate repeatable workflows
- **Hooks** — configured in `.claude/settings.json` to automate pre/post actions around tool calls
- **Story-per-session discipline** — each implementation story gets its own Claude Code session, keeping context focused and making reviews clean

**Key docs:**

| Resource | What it covers |
|----------|---------------|
| [Claude Code Documentation](https://code.claude.com/docs/en/overview) | Full CLI reference — installation, configuration, CLAUDE.md, IDE integrations |
| [Claude Code Hooks](https://code.claude.com/docs/en/advanced-usage/hooks) | How to automate pre/post tool-call actions with shell hooks |
| [Claude Code MCP](https://code.claude.com/docs/en/advanced-usage/mcp) | Connecting Claude Code to external tools via Model Context Protocol |
| [Claude Code Skills / Slash Commands](https://code.claude.com/docs/en/advanced-usage/custom-slash-commands) | Writing reusable workflow automations |
| [Anthropic Claude API](https://docs.anthropic.com/en/api/getting-started) | Direct API reference for building custom Claude-powered tools |

---

## Repository Map

```
ai-agentic-workflow/
├── README.md                          ← You are here — newcomer guide
├── CLAUDE.md                          ← Claude Code guidance (auto-loaded)
├── .gitignore
│
├── menu-recommondation/               ── Project 1: AI menu POC — shows the ai/ pattern
│   ├── CLAUDE.md                      ← Claude Code commands & session guide
│   ├── README.md                      ← Full project docs, API reference, env vars
│   ├── ARCHITECTURE.md                ← System diagram, data flow, DB schema
│   ├── docker-compose.yml             ← Full stack (local + prod profiles)
│   ├── ai/                            ── AI methodology artifacts
│   │   ├── AI_METHODOLOGY_SUMMARY.md  ← Master guide: task → plan → implement → review
│   │   ├── context/                   ← Context files loaded at every Claude session start
│   │   │   ├── product.md             ← User flows, personas, product decisions
│   │   │   ├── architecture.md        ← Service map, LLM switching, deployment
│   │   │   ├── coding_guidelines.md   ← Language & API conventions
│   │   │   ├── agents.md              ← LangChain patterns, tool docstring rules
│   │   │   └── testing_strategy.md    ← Test patterns per service
│   │   ├── tasks/                     ← Task spec files (one per feature)
│   │   ├── plans/                     ← Implementation plans (written before coding)
│   │   ├── reviews/                   ← AI code review records
│   │   └── prompts/                   ← Reusable prompts: planner, executor, reviewer
│   ├── frontend/                      ← React + Vite (port 5173)
│   ├── menu-service/                  ← Go + Gin, MCP Server (port 8081)
│   ├── user-service/                  ← Go + Gin (port 8082)
│   ├── web-search-service/            ← Go + Gin + Tavily API (port 8083)
│   ├── recommendation-service/        ← Python FastAPI + LangChain agent (port 8000)
│   └── init-scripts/                  ← PostgreSQL schema + embedding seed
│
└── field-time-and-attendance/         ── Project 2: FieldTime — shows the full BMad pattern
    ├── field-time-app/                ← React Native / Expo SDK 54
    │   ├── claude.md                  ← App-level patterns, import rules, styling
    │   └── src/
    │       ├── app/                   ← Expo Router file-based routes
    │       ├── features/              ← Feature modules
    │       └── components/ui/         ← Shared UI component library
    ├── field-time-api/                ← NestJS 11 + TypeORM (port 3000)
    │   └── src/
    │       ├── tenant/                ← Schema-per-tenant multi-tenancy
    │       └── database/migrations/   ← TypeORM migrations
    ├── _bmad-output/                  ── All BMad phase outputs
    │   ├── planning-artifacts/        ← PRD, architecture, UX spec, epics (Phases 1-3)
    │   └── implementation-artifacts/  ← Per-story implementation specs (Phase 4 input)
    ├── docs/                          ── Team documentation & onboarding
    │   ├── bmad-developer-onboarding-guide.md     ← Start here — 30-min primer
    │   ├── BMAD_Workflow_Session_Management_Guide.md
    │   ├── Executive_Summary_BMad_Methodology_FieldTime.md
    │   └── *.pptx                     ← Executive & onboarding decks
    ├── ESTIMATION-GUIDE.md
    └── TRELLO-QUICK-START.md
```

---

## Newcomer Guide — Where to Start

### Step 1 — Understand the methodology first

These are not typical projects where you clone, run, and start coding. The methodology is the point — the running code is evidence it works.

| Document | What you will learn |
|----------|---------------------|
| [`field-time-and-attendance/docs/bmad-developer-onboarding-guide.md`](field-time-and-attendance/docs/bmad-developer-onboarding-guide.md) | The full picture: what spec-driven AI development is, how Claude Code is used as a runtime, what BMad adds on top, and what your role looks like day-to-day |
| [`menu-recommondation/ai/AI_METHODOLOGY_SUMMARY.md`](menu-recommondation/ai/AI_METHODOLOGY_SUMMARY.md) | The task → plan → implement → review cycle applied to a real feature |
| [`field-time-and-attendance/docs/BMAD_Workflow_Session_Management_Guide.md`](field-time-and-attendance/docs/BMAD_Workflow_Session_Management_Guide.md) | Phase gate discipline — when a fresh Claude Code session is required |

### Step 2 — Study the two project patterns side by side

**Project 1 (menu-recommondation)** shows the **lightweight `ai/` folder pattern** — suitable for a single developer or a small team. Context files live in `ai/context/`, task specs in `ai/tasks/`, plans in `ai/plans/`.

**Project 2 (field-time-and-attendance)** shows the **full BMad enterprise pattern** — phase-gated outputs in `_bmad-output/planning-artifacts/` (Phases 1-3) with per-story implementation specs in `_bmad-output/implementation-artifacts/` (Phase 4 input). This scales to multi-developer teams with clear handoff points.

### Step 3 — Navigate a specific project

**To understand the Menu Recommendation project:**

| Step | Document | Why |
|------|----------|-----|
| 1 | [`menu-recommondation/README.md`](menu-recommondation/README.md) | Overview, service ports, API reference, env vars |
| 2 | [`menu-recommondation/ARCHITECTURE.md`](menu-recommondation/ARCHITECTURE.md) | System diagram, data flow, PostgreSQL schema |
| 3 | [`ai/context/product.md`](menu-recommondation/ai/context/product.md) | User flows, personas, key product decisions |
| 4 | [`ai/context/architecture.md`](menu-recommondation/ai/context/architecture.md) | Service map, LLM provider switching, deployment |
| 5 | [`ai/context/coding_guidelines.md`](menu-recommondation/ai/context/coding_guidelines.md) | Python, Go, React, and API conventions |

**To understand the FieldTime project:**

| Step | Document | Why |
|------|----------|-----|
| 1 | [`_bmad-output/planning-artifacts/prd.md`](field-time-and-attendance/_bmad-output/planning-artifacts/prd.md) | What the product is, why it exists, 45 functional requirements |
| 2 | [`_bmad-output/planning-artifacts/architecture.md`](field-time-and-attendance/_bmad-output/planning-artifacts/architecture.md) | All tech stack decisions with rationale, multi-tenancy and offline sync design |
| 3 | [`_bmad-output/planning-artifacts/ux-design-specification.md`](field-time-and-attendance/_bmad-output/planning-artifacts/ux-design-specification.md) | Screen layouts, interaction patterns, design tokens |
| 4 | [`_bmad-output/planning-artifacts/epics.md`](field-time-and-attendance/_bmad-output/planning-artifacts/epics.md) | All 7 epics with stories, acceptance criteria, and dependency graph |
| 5 | [`field-time-app/claude.md`](field-time-and-attendance/field-time-app/claude.md) | Mobile app patterns: routing, state, forms, styling, import rules |

### Step 4 — Implement a story

1. Find your story in [`_bmad-output/planning-artifacts/epics.md`](field-time-and-attendance/_bmad-output/planning-artifacts/epics.md).
2. Open the matching file in [`_bmad-output/implementation-artifacts/`](field-time-and-attendance/_bmad-output/implementation-artifacts/) — e.g. `1-2-user-login-with-email-and-password.md`.
3. Read it fully. It contains acceptance criteria, file-level code patterns, and test requirements.
4. Start a fresh Claude Code session, load the relevant context files, and pass the story spec as the task.

---

## Project 1 — Menu Recommendation System

### What It Is

A **proof-of-concept microservices system** demonstrating agentic AI applied to a product feature. An LLM agent (LangChain ReAct loop + Google Gemini / AWS Bedrock / Ollama) autonomously decides which tools to call — semantic vector search, structured filtering, or live web enrichment — to answer a plain-language menu query.

This project demonstrates the **`ai/` context-file pattern**: how to structure persistent AI knowledge so that every Claude Code session for the project starts with the same grounding, producing consistent output across sessions and developers.

**Key technical concepts:**
- **MCP (Model Context Protocol):** Go microservices act as MCP Servers; the Python FastAPI service is the MCP Client that hosts the agent
- **RAG with pgvector:** 3072-dimensional Gemini embeddings enable semantic (meaning-based) menu search, not keyword matching
- **Provider-agnostic LLM:** a single `LLM_PROVIDER` env var switches between Gemini, Ollama, OpenAI, or a mock — no code changes

### Quick Start

**Prerequisites:** Docker Desktop, Google Gemini API key, Tavily API key.

```bash
cd menu-recommondation
cp .env.example .env           # add GOOGLE_API_KEY and TAVILY_API_KEY
docker compose --profile local up --build
```

Open `http://localhost:5173`. To switch LLM provider, update `LLM_PROVIDER` in `.env` then:

```bash
docker compose --profile local up -d recommendation-service-local
```

Individual service commands (without Docker): [`menu-recommondation/CLAUDE.md`](menu-recommondation/CLAUDE.md)

### Document Map

| Document | What to read it for |
|----------|---------------------|
| [`README.md`](menu-recommondation/README.md) | Service ports, full API reference, env var list, LLM switching guide |
| [`ARCHITECTURE.md`](menu-recommondation/ARCHITECTURE.md) | System diagram, Mermaid data flow, PostgreSQL + pgvector schema |
| [`ai/context/product.md`](menu-recommondation/ai/context/product.md) | User flows, personas, product decisions |
| [`ai/context/architecture.md`](menu-recommondation/ai/context/architecture.md) | Service map, LLM provider switching, deployment profiles |
| [`ai/context/coding_guidelines.md`](menu-recommondation/ai/context/coding_guidelines.md) | Python, Go, React, and API design conventions |
| [`ai/context/agents.md`](menu-recommondation/ai/context/agents.md) | LangChain ReAct patterns, tool docstring rules, observability |
| [`ai/context/testing_strategy.md`](menu-recommondation/ai/context/testing_strategy.md) | Unit / integration / E2E testing patterns per service |
| [`ai/context/decisions_log.md`](menu-recommondation/ai/context/decisions_log.md) | Chronological log of architectural decisions and rationale |
| [`ai/AI_METHODOLOGY_SUMMARY.md`](menu-recommondation/ai/AI_METHODOLOGY_SUMMARY.md) | Master guide to the task → plan → implement → review cycle |

> **Claude Code session start:** load context files in this order — `product.md` → `architecture.md` → `coding_guidelines.md` → others as needed.

### Tech Stack Docs

| Technology | Docs | Role in this project |
|------------|------|----------------------|
| LangChain | [python.langchain.com](https://python.langchain.com/docs/introduction/) | ReAct agent loop, tool orchestration |
| LangChain ReAct | [ReAct how-to](https://python.langchain.com/docs/how_to/migrate_agent/) | Agent reasoning + tool-calling pattern |
| FastAPI | [fastapi.tiangolo.com](https://fastapi.tiangolo.com/) | Recommendation service HTTP layer |
| Google Gemini API | [ai.google.dev](https://ai.google.dev/gemini-api/docs) | LLM reasoning + vector embeddings |
| pgvector | [github.com/pgvector](https://github.com/pgvector/pgvector) | Semantic similarity search in PostgreSQL |
| Gin (Go) | [gin-gonic.com](https://gin-gonic.com/docs/) | HTTP framework for all Go microservices |
| MCP (Model Context Protocol) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Structured AI-to-service tool calling pattern |
| Tavily API | [docs.tavily.com](https://docs.tavily.com/) | Real-time web search enrichment |
| Docker Compose | [docs.docker.com](https://docs.docker.com/compose/) | Multi-service local orchestration |

---

## Project 2 — Field Time & Attendance (FieldTime)

### What It Is

**FieldTime** is a field-first mobile SaaS application that replaces manual spreadsheet time tracking for construction foremen and their crews. Built entirely through the full BMad phase-gated workflow, it demonstrates what a team using spec-driven AI development actually produces at every stage — from executive briefs and architecture decision records through to story-level implementation specs that Claude Code executes against.

This project shows the **full BMad enterprise pattern**: phase outputs are stored in `_bmad-output/` as durable, committed artifacts. Any developer (human or AI) can start from a story spec and produce code that matches the architecture and UX decisions made weeks earlier, without needing to re-derive context.

**Three user roles:** Foreman (time entry) · Site Admin (job & crew configuration) · HR Admin (review, flag, approve, export)

**Stack:** React Native (Expo SDK 54) + NestJS 11 + PostgreSQL (schema-per-tenant multi-tenancy) + WatermelonDB (offline-first sync)

### Quick Start

**Prerequisites:** Node.js 18+, PostgreSQL 15+, `pnpm` for the mobile app.

#### Backend API

```bash
cd field-time-and-attendance/field-time-api
npm install
cp .env.example .env           # set DATABASE_* and JWT_* values
npm run migration:run
npm run start:dev              # http://localhost:3000
```

Swagger UI: `http://localhost:3000/api/docs`

| Command | Purpose |
|---------|---------|
| `npm run start:dev` | Dev server with watch mode |
| `npm run test` | Unit tests |
| `npm run test:cov` | Tests with coverage report |
| `npm run lint` | ESLint |
| `npm run migration:run` | Apply pending migrations |
| `npm run migration:generate -- src/database/migrations/Name` | Generate migration from entities |
| `npm run migration:revert` | Revert last migration |

#### Mobile App

> `pnpm` is enforced — the `preinstall` hook blocks npm and yarn.

```bash
cd field-time-and-attendance/field-time-app
pnpm install
cp .env.example .env           # set EXPO_PUBLIC_API_URL
pnpm start                     # Expo dev server
pnpm ios                       # iOS simulator
pnpm test                      # Jest
pnpm check-all                 # lint + type-check + translations + test
pnpm e2e-test                  # Maestro E2E tests
```

### Document Map

| Document | What to read it for |
|----------|---------------------|
| [`docs/bmad-developer-onboarding-guide.md`](field-time-and-attendance/docs/bmad-developer-onboarding-guide.md) | **Start here** — spec-driven AI development + BMad Method, 30-min primer for the team |
| [`docs/Executive_Summary_BMad_Methodology_FieldTime.md`](field-time-and-attendance/docs/Executive_Summary_BMad_Methodology_FieldTime.md) | Executive summary of every BMad phase applied to this project, lessons learned |
| [`docs/BMAD_Workflow_Session_Management_Guide.md`](field-time-and-attendance/docs/BMAD_Workflow_Session_Management_Guide.md) | Phase gate rules — when a fresh Claude Code session is required |
| [`_bmad-output/planning-artifacts/prd.md`](field-time-and-attendance/_bmad-output/planning-artifacts/prd.md) | Product vision, 45 functional requirements, 26 non-functional requirements |
| [`_bmad-output/planning-artifacts/architecture.md`](field-time-and-attendance/_bmad-output/planning-artifacts/architecture.md) | All tech stack decisions with rationale; multi-tenancy and offline sync design |
| [`_bmad-output/planning-artifacts/ux-design-specification.md`](field-time-and-attendance/_bmad-output/planning-artifacts/ux-design-specification.md) | Screen layouts, interaction patterns, design tokens |
| [`_bmad-output/planning-artifacts/epics.md`](field-time-and-attendance/_bmad-output/planning-artifacts/epics.md) | All 7 epics with stories, acceptance criteria, and dependencies |
| [`_bmad-output/planning-artifacts/implementation-readiness-report-2026-05-12.md`](field-time-and-attendance/_bmad-output/planning-artifacts/implementation-readiness-report-2026-05-12.md) | Pre-sprint readiness check and risk flags |
| [`field-time-app/claude.md`](field-time-and-attendance/field-time-app/claude.md) | Mobile app: routing, state management, forms, styling, absolute import rules |
| [`field-time-api/README.md`](field-time-and-attendance/field-time-api/README.md) | API setup, npm scripts, environment variable reference |
| [`ESTIMATION-GUIDE.md`](field-time-and-attendance/ESTIMATION-GUIDE.md) | Fibonacci story point scale with examples per epic |
| [`TRELLO-QUICK-START.md`](field-time-and-attendance/TRELLO-QUICK-START.md) | Trello board integration and sync setup |

### Tech Stack Docs

| Technology | Docs | Role in this project |
|------------|------|----------------------|
| Expo (React Native) | [docs.expo.dev](https://docs.expo.dev/) | Mobile app runtime and build system |
| Expo Router | [expo.dev/router](https://docs.expo.dev/router/introduction/) | File-based routing (`src/app/`) |
| NestJS | [docs.nestjs.com](https://docs.nestjs.com/) | Backend framework (modules, guards, decorators) |
| TypeORM | [typeorm.io](https://typeorm.io/) | ORM + migration management for PostgreSQL |
| WatermelonDB | [nozbe.github.io/WatermelonDB](https://nozbe.github.io/WatermelonDB/) | Offline-first local database with sync |
| Zustand | [docs.pmnd.rs/zustand](https://docs.pmnd.rs/zustand/getting-started/introduction) | Lightweight global state management |
| TanStack Query | [tanstack.com/query](https://tanstack.com/query/latest/docs/framework/react/overview) | Server state, data fetching, caching |
| TanStack Form | [tanstack.com/form](https://tanstack.com/form/latest) | Type-safe form handling |
| Zod | [zod.dev](https://zod.dev/) | Schema validation for forms and API boundaries |
| NativeWind | [nativewind.dev](https://www.nativewind.dev/) | Tailwind CSS utility classes for React Native |
| EAS Build | [docs.expo.dev/build](https://docs.expo.dev/build/introduction/) | Cloud build service for iOS and Android |
| Maestro | [maestro.mobile.dev](https://maestro.mobile.dev/) | E2E mobile test automation |
| react-native-keychain | [github](https://github.com/oblador/react-native-keychain) | Secure JWT storage (iOS Keychain / Android Keystore) |
| MMKV | [github](https://github.com/mrousavy/react-native-mmkv) | Fast encrypted local storage |

### Story Implementation Index

Before writing a single line of code for any story, open its guide from [`_bmad-output/implementation-artifacts/`](field-time-and-attendance/_bmad-output/implementation-artifacts/). Each file is the Claude Code session brief for that story — acceptance criteria, file-level patterns, and test requirements.

| Epic | Stories |
|------|---------|
| **Epic 0 — Project Setup & Infrastructure** | [0-1 React Native init](field-time-and-attendance/_bmad-output/implementation-artifacts/0-1-initialize-react-native-mobile-project-with-obytes-starter.md) · [0-2 NestJS init](field-time-and-attendance/_bmad-output/implementation-artifacts/0-2-initialize-nestjs-backend-with-multi-tenancy-foundation.md) · [0-3 Docker](field-time-and-attendance/_bmad-output/implementation-artifacts/0-3-set-up-docker-development-environment.md) · [0-4 CI/CD](field-time-and-attendance/_bmad-output/implementation-artifacts/0-4-configure-ci-cd-pipeline-with-github-actions.md) |
| **Epic 1 — Authentication & Access Control** | [1-1 Registration](field-time-and-attendance/_bmad-output/implementation-artifacts/1-1-user-registration-and-profile-storage.md) · [1-2 Login](field-time-and-attendance/_bmad-output/implementation-artifacts/1-2-user-login-with-email-and-password.md) · [1-3 Session timeout](field-time-and-attendance/_bmad-output/implementation-artifacts/1-3-session-timeout-and-forced-re-authentication.md) · [1-4 Logout](field-time-and-attendance/_bmad-output/implementation-artifacts/1-4-user-logout-and-session-cleanup.md) · [1-5 RBAC](field-time-and-attendance/_bmad-output/implementation-artifacts/1-5-role-based-access-control-rbac.md) · [1-6 Token storage](field-time-and-attendance/_bmad-output/implementation-artifacts/1-6-secure-token-storage-and-refresh.md) |
| **Epic 2 — Multi-Tenancy** | [2-1 Schema creation](field-time-and-attendance/_bmad-output/implementation-artifacts/2-1-database-schema-creation-per-tenant.md) · [2-2 Request routing](field-time-and-attendance/_bmad-output/implementation-artifacts/2-2-multi-tenant-request-routing-with-typeorm.md) · [2-3 Cross-tenant guard](field-time-and-attendance/_bmad-output/implementation-artifacts/2-3-cross-tenant-access-prevention-via-api-guards.md) · [2-4 Audit trail](field-time-and-attendance/_bmad-output/implementation-artifacts/2-4-audit-trail-for-multi-tenant-data-access.md) |
| **Epic 3 — Admin Configuration** | [3-1 Dashboard](field-time-and-attendance/_bmad-output/implementation-artifacts/3-1-site-admin-dashboard-layout.md) · [3-2 Create job](field-time-and-attendance/_bmad-output/implementation-artifacts/3-2-create-new-job-with-auto-generated-job-code.md) · [3-3 Work phases](field-time-and-attendance/_bmad-output/implementation-artifacts/3-3-define-work-phases-for-a-job.md) · [3-4 Crew roster](field-time-and-attendance/_bmad-output/implementation-artifacts/3-4-manage-crew-roster-add-remove-workers.md) · [3-5 CSV import](field-time-and-attendance/_bmad-output/implementation-artifacts/3-5-import-crew-roster-from-csv.md) · [3-6 Config update](field-time-and-attendance/_bmad-output/implementation-artifacts/3-6-update-configuration-anytime-no-lock-out.md) |
| **Epic 4 — Time Entry UI** | [4-1 Design system](field-time-and-attendance/_bmad-output/implementation-artifacts/4-1-implement-design-system-and-color-tokens.md) · [4-2 Matrix component](field-time-and-attendance/_bmad-output/implementation-artifacts/4-2-create-time-entry-matrix-component.md) · [4-3 Clock in/out](field-time-and-attendance/_bmad-output/implementation-artifacts/4-3-one-tap-clock-in-clock-out-with-visual-feedback.md) · [4-4 Edit entry](field-time-and-attendance/_bmad-output/implementation-artifacts/4-4-edit-time-entry-during-the-day.md) · [4-5 Submit](field-time-and-attendance/_bmad-output/implementation-artifacts/4-5-review-and-submit-timecards.md) · [4-6 Responsive layout](field-time-and-attendance/_bmad-output/implementation-artifacts/4-6-mobile-optimized-responsive-layout.md) |
| **Epic 5 — Offline Sync** | [5-1 WatermelonDB setup](field-time-and-attendance/_bmad-output/implementation-artifacts/5-1-local-data-storage-with-watermelondb.md) · [5-2 Background sync](field-time-and-attendance/_bmad-output/implementation-artifacts/5-2-background-sync-with-last-write-wins-conflict-resolution.md) · [5-3 Sync queue](field-time-and-attendance/_bmad-output/implementation-artifacts/5-3-offline-sync-queue-and-retry-mechanism.md) · [5-4 Status indicators](field-time-and-attendance/_bmad-output/implementation-artifacts/5-4-sync-status-indicators-saved-synced.md) · [5-5 Silent sync](field-time-and-attendance/_bmad-output/implementation-artifacts/5-5-offline-mode-silent-invisible-sync.md) |
| **Epic 6 — Corrections & Audit Trail** | [6-1 Edit today](field-time-and-attendance/_bmad-output/implementation-artifacts/6-1-edit-timecard-entries-for-current-day.md) · [6-2 Edit past](field-time-and-attendance/_bmad-output/implementation-artifacts/6-2-edit-past-timecard-entries-retroactive-corrections.md) · [6-3 Correction notes](field-time-and-attendance/_bmad-output/implementation-artifacts/6-3-add-correction-notes-and-explanation.md) · [6-4 Audit trail](field-time-and-attendance/_bmad-output/implementation-artifacts/6-4-audit-trail-with-timestamps-and-user-attribution.md) · [6-5 HR visibility](field-time-and-attendance/_bmad-output/implementation-artifacts/6-5-hr-visibility-into-correction-history.md) |
| **Epic 7 — HR Approval Workflow** | [7-1 HR dashboard](field-time-and-attendance/_bmad-output/implementation-artifacts/7-1-hr-dashboard-with-timecard-list-and-status-filtering.md) · [7-2 Flag for review](field-time-and-attendance/_bmad-output/implementation-artifacts/7-2-flag-timecards-for-review.md) · [7-3 Foreman response](field-time-and-attendance/_bmad-output/implementation-artifacts/7-3-foreman-responds-to-flagged-entries.md) · [7-4 Approve](field-time-and-attendance/_bmad-output/implementation-artifacts/7-4-approve-individual-timecards.md) · [7-5 Batch approve](field-time-and-attendance/_bmad-output/implementation-artifacts/7-5-batch-approve-timecards.md) · [7-6 Export](field-time-and-attendance/_bmad-output/implementation-artifacts/7-6-export-timecards-for-payroll.md) |

---

## Prerequisites

| Tool | Version | Where to get it | Used by |
|------|---------|-----------------|---------|
| Node.js | 18+ | [nodejs.org](https://nodejs.org/) | field-time-api, menu frontend |
| pnpm | latest | [pnpm.io](https://pnpm.io/installation) | field-time-app (enforced — npm/yarn blocked) |
| Go | 1.21+ | [go.dev](https://go.dev/dl/) | menu-service, user-service, web-search-service |
| Python | 3.11+ | [python.org](https://www.python.org/downloads/) | recommendation-service |
| PostgreSQL | 15+ | [postgresql.org](https://www.postgresql.org/download/) | field-time-api local dev |
| Docker Desktop | latest | [docker.com](https://www.docker.com/products/docker-desktop/) | menu-recommondation full stack |
| Expo CLI | latest | [docs.expo.dev/get-started](https://docs.expo.dev/get-started/installation/) | field-time-app dev |
| EAS CLI | latest | [docs.expo.dev/build](https://docs.expo.dev/build/introduction/) | field-time-app production builds |

**API keys for menu-recommondation:**

| Key | Required for | Where to get it |
|-----|--------------|-----------------|
| `GOOGLE_API_KEY` | Default LLM + embeddings | [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `TAVILY_API_KEY` | Web search enrichment | [tavily.com](https://tavily.com/) |
| `AWS_*` credentials | `--profile prod` (Bedrock) only | [AWS console](https://console.aws.amazon.com/) |
| Ollama running locally | `LLM_PROVIDER=ollama` only | [ollama.ai](https://ollama.ai/) |

---

## Further Reading

| Resource | What it covers |
|----------|---------------|
| [Claude Code Documentation](https://code.claude.com/docs/en/overview) | Official docs for the Claude Code CLI — setup, CLAUDE.md, skills, hooks, MCP, IDE integrations |
| [BMad Method Documentation](https://docs.bmad-method.org/) | Full BMad Method reference — agent personas, phase workflows, skill library, and team patterns |
| [BMad Code Community](https://www.bmadcode.com/) | BMad community hub — templates, examples, and guides for agentic development teams |
| [Anthropic Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) | How to write prompts and specs that produce reliable, consistent AI output |
| [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) | Specification for structured AI-to-tool communication used in the menu project |
| [LangChain Documentation](https://python.langchain.com/docs/introduction/) | Framework for building LLM agents and chains (used in recommendation-service) |
