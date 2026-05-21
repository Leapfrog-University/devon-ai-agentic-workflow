# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a monorepo containing two independent full-stack projects. Each has its own CLAUDE.md or claude.md with detailed dev commands:

| Project | Path | Purpose |
|---------|------|---------|
| Menu Recommendation | `menu-recommondation/` | AI-powered restaurant menu POC (microservices) |
| Field Time & Attendance | `field-time-and-attendance/` | Mobile SaaS for field crew time tracking (active development) |

---

## menu-recommondation

See `menu-recommondation/CLAUDE.md` for the full guide. Key points:

**Architecture:** React frontend → Python FastAPI AI agent (MCP Client, LangChain ReAct loop) → Go microservices (MCP Servers) → PostgreSQL + pgvector. LLM provider is switchable via `LLM_PROVIDER` env var (gemini / ollama / openai / mock).

**Run (all services via Docker Compose):**
```bash
cd menu-recommondation
docker compose --profile local up --build   # local dev (Gemini/Ollama)
docker compose --profile prod up --build    # production (AWS Bedrock)
```

**Individual services:**
```bash
# Frontend (port 5173)
cd menu-recommondation/frontend && npm run dev

# Go services (menu-service, user-service, web-search-service)
cd menu-recommondation/menu-service && go test ./... && go run ./cmd/api/...

# Python recommendation service (port 8000)
cd menu-recommondation/recommendation-service
LLM_PROVIDER=gemini uvicorn app.main:app --reload --port 8000
```

---

## field-time-and-attendance

This project is in active development. Consult `_bmad-output/` for planning artifacts and `_bmad-output/implementation-artifacts/` for per-story implementation guides.

### field-time-api (NestJS 11 + TypeORM + PostgreSQL)

```bash
cd field-time-and-attendance/field-time-api
npm install
cp .env.example .env      # configure DATABASE_* and JWT_* vars
npm run migration:run     # apply pending TypeORM migrations
npm run start:dev         # dev server on port 3000 (watch mode)
npm run test              # unit tests
npm run test:cov          # with coverage
npm run lint              # ESLint
npm run migration:generate -- src/database/migrations/MigrationName   # generate from entities
npm run migration:revert  # revert last migration
```

Swagger UI: `http://localhost:3000/api/docs`

### field-time-app (React Native / Expo SDK 54)

Uses `pnpm` (enforced via `preinstall` hook — do not use npm/yarn).

```bash
cd field-time-and-attendance/field-time-app
pnpm install
pnpm start              # Expo dev server
pnpm ios                # run on iOS simulator
pnpm lint               # ESLint
pnpm type-check         # TypeScript (no emit)
pnpm test               # Jest
pnpm check-all          # lint + type-check + translations + test
pnpm test:watch         # Jest in watch mode
pnpm e2e-test           # Maestro E2E tests
```

See `field-time-and-attendance/field-time-app/claude.md` for full patterns (routing, state, forms, styling, imports).

---

## Architecture: field-time-and-attendance

**Mobile app** (`field-time-app`): Expo Router (file-based routing under `src/app/`), Zustand for auth state, React Query for server state, TanStack Form + Zod for forms, NativeWind/Tailwind for styles, MMKV for secure local storage, WatermelonDB + SQLite for offline-first sync. Always use `@/` absolute imports.

**Backend** (`field-time-api`): NestJS 11 with TypeORM, PostgreSQL schema-per-tenant multi-tenancy. The `TenantModule` handles switching the active schema per request (stub in Epic 0, fully wired in Story 2.2). Migrations live in `src/database/migrations/`. JWT auth (access token in memory, refresh token in keychain).

**Multi-tenancy pattern:** One PostgreSQL schema per tenant (`tenant_<id>`). The `TenantGuard` extracts tenant ID from the request and calls `TenantService.setSchema()` before any DB operation.

**Offline sync strategy:** Outbox pattern + last-write-wins conflict resolution. WatermelonDB handles local queuing; sync runs on connectivity restoration.

**Planning artifacts** are in `_bmad-output/`:
- `planning-artifacts/` — PRD, architecture decisions, UX specs, epics
- `implementation-artifacts/` — per-story implementation guides (e.g. `1-2-user-login-with-email-and-password.md`)

Read the relevant story artifact before implementing a story.
