---
story_id: "0-2"
epic: "0"
title: "Initialize NestJS Backend with Multi-Tenancy Foundation"
status: "ready-for-dev"
points: 8
complexity: "very-high"
sprint: 0
---

# Story 0.2: Initialize NestJS Backend with Multi-Tenancy Foundation

Status: ready-for-dev

## Story

As a backend developer,
I want to initialize a NestJS project with TypeORM, PostgreSQL, and a documented schema-based multi-tenancy pattern,
so that the backend API has a solid, security-first foundation that all future stories can build on without re-architecting.

## Acceptance Criteria

1. **Given** a new backend directory, **when** the NestJS initialization command runs, **then** a project named `field-time-api` is created with TypeScript strict mode enabled and NestJS 11+.

2. **Given** the initialized project, **when** the database configuration is inspected, **then** TypeORM is configured with the PostgreSQL driver, connection pooling, and environment-based credentials (no hardcoded values anywhere).

3. **Given** the initialized project, **when** `npm run start:dev` is run with a running PostgreSQL instance, **then** the API server starts on port 3000 and logs a JSON startup message with no errors.

4. **Given** the initialized project, **when** the logging configuration is inspected, **then** Winston is configured as the NestJS logger outputting structured JSON with fields: `timestamp`, `level`, `message`, `context`.

5. **Given** any API request that causes an unhandled exception, **when** the global exception filter catches it, **then** the response follows the standard error format: `{ statusCode, message, error, details }`.

6. **Given** the initialized project, **when** the multi-tenancy module is inspected, **then** a `TenantModule` exists with a stubbed `TenantGuard` and `TenantService` that document the schema-switching pattern in code comments — full wiring is deferred to Story 2.2.

7. **Given** the initialized project, **when** TypeORM migrations are inspected, **then** the migrations CLI is configured, a `migrations/` directory exists, and `npm run migration:run` executes without error against the `public` schema.

8. **Given** the initialized project, **when** `npm run test` is run, **then** the default Jest test suite passes with zero failures.

9. **Given** the initialized project, **when** `GET /health` is called, **then** the API returns `{ "status": "ok", "timestamp": "<ISO8601>" }` with HTTP 200.

10. **Given** the initialized project, **when** the project root is inspected, **then** a `.env.example` listing all required environment variables and an updated `README.md` with setup instructions are present.

11. **Given** the initialized project, **when** the repo is pushed to GitHub, **then** `.github/workflows/ci.yml` is updated to include a `backend` job running lint, test, and build (alongside the `mobile` job from Story 0-1).

12. **Given** the initialized project, **when** `/api/docs` is accessed in a browser, **then** Swagger UI renders with at least the health check endpoint documented.

## Tasks / Subtasks

- [ ] **Task 1 — Initialize NestJS project** (AC: 1)
  - [ ] Confirm Node.js 18+ is installed: `node --version`
  - [ ] Run: `npx @nestjs/cli@latest new field-time-api --strict` (the `--strict` flag enables TypeScript strict mode)
  - [ ] Select `npm` as the package manager when prompted
  - [ ] Verify `tsconfig.json` has `"strict": true` under `compilerOptions`
  - [ ] Verify NestJS version is 11+: check `@nestjs/core` version in `package.json`
  - [ ] Pin all dependency versions (no `^` or `~` in `package.json`) — same discipline as Story 0-1

- [ ] **Task 2 — Configure TypeORM with PostgreSQL** (AC: 2)
  - [ ] Install: `npm install @nestjs/typeorm typeorm pg @nestjs/config`
  - [ ] Create `src/config/database.config.ts` reading `DATABASE_HOST`, `DATABASE_PORT`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_NAME` from environment via `ConfigService`
  - [ ] Configure `TypeOrmModule.forRootAsync()` in `AppModule` using `ConfigService` — never hardcode credentials
  - [ ] Set connection pool: `extra: { max: 10, idleTimeoutMillis: 30000 }`
  - [ ] Set `synchronize: false` — this is NON-NEGOTIABLE (see Dev Notes)
  - [ ] Set `logging: ['error', 'warn']` for TypeORM query logging

- [ ] **Task 3 — Configure Winston structured logging** (AC: 4)
  - [ ] Install: `npm install winston nest-winston`
  - [ ] Create `src/config/logger.config.ts` with Winston JSON format and levels: `error`, `warn`, `info`, `debug`
  - [ ] Wire Winston as NestJS logger in `main.ts` via `app.useLogger()`
  - [ ] Verify log output format matches: `{ "timestamp": "...", "level": "info", "message": "...", "context": "..." }`
  - [ ] Verify no passwords, tokens, or API keys appear in any log output

- [ ] **Task 4 — Implement global exception filter** (AC: 5)
  - [ ] Create `src/common/filters/http-exception.filter.ts` implementing `ExceptionFilter`
  - [ ] Catch ALL exceptions: both `HttpException` subtypes and unknown errors
  - [ ] Unknown/500 errors: log full stack trace internally, return generic `"An unexpected error occurred"` to client (never expose internals)
  - [ ] Wire globally in `main.ts` with `app.useGlobalFilters()`
  - [ ] Write unit test verifying filter returns correct JSON shape for both a 400 `BadRequestException` and an unknown error (500)

- [ ] **Task 5 — Create TenantModule with multi-tenancy stub** (AC: 6)
  - [ ] Create `src/tenant/` directory (kebab-case per architecture conventions)
  - [ ] Create `src/tenant/tenant.module.ts`, `src/tenant/tenant.guard.ts`, `src/tenant/tenant.service.ts`
  - [ ] Add JSDoc comment in `tenant.guard.ts` documenting the full schema-switching flow (see Dev Notes)
  - [ ] `TenantService.setSchema(tenantId: string)` stub: logs the intent, returns `Promise<void>` — wired to TypeORM in Story 2.2
  - [ ] Register `TenantModule` in `AppModule` — do NOT apply the guard globally yet (Story 2.2)

- [ ] **Task 6 — Configure TypeORM migrations CLI** (AC: 7)
  - [ ] Create `src/database/migrations/` directory (empty — first real migration in Story 2.1)
  - [ ] Create `src/database/data-source.ts` as the standalone TypeORM `DataSource` used by CLI
  - [ ] Add to `package.json` scripts:
    - `"migration:generate": "typeorm migration:generate -d src/database/data-source.ts"`
    - `"migration:run": "typeorm migration:run -d src/database/data-source.ts"`
    - `"migration:revert": "typeorm migration:revert -d src/database/data-source.ts"`
  - [ ] Run `npm run migration:run` and confirm it completes without error (zero-migration first run is acceptable)

- [ ] **Task 7 — Add health check endpoint** (AC: 9)
  - [ ] Install: `npm install @nestjs/terminus`
  - [ ] Create `src/health/health.controller.ts` with `GET /health`
  - [ ] Response must be: `{ "status": "ok", "timestamp": "<ISO8601 string>" }`
  - [ ] Register `HealthModule` in `AppModule`
  - [ ] Write unit test verifying endpoint returns HTTP 200 with correct response shape

- [ ] **Task 8 — Configure Swagger/OpenAPI** (AC: 12)
  - [ ] Install: `npm install @nestjs/swagger swagger-ui-express`
  - [ ] Wire in `main.ts`: `SwaggerModule.setup('api/docs', app, document)`
  - [ ] Set title: "FieldTime API", version: "1.0", description: "Field Time & Attendance API"
  - [ ] Confirm health endpoint is visible at `http://localhost:3000/api/docs`

- [ ] **Task 9 — Configure rate limiting** (AC: 1 — architecture compliance)
  - [ ] `express-rate-limit` should already be installed from pre-install in Task 10 below
  - [ ] Wire globally in `main.ts`: `app.use(rateLimit({ windowMs: 60_000, max: 100 }))`
  - [ ] This satisfies architecture Decision 6 (100 req/min per IP)

- [ ] **Task 10 — Pre-install Sprint 1 dependencies** (AC: 1 — prevents dependency churn mid-sprint)
  - [ ] Install auth: `npm install @nestjs/jwt @nestjs/passport passport passport-jwt bcrypt`
  - [ ] Install types: `npm install -D @types/passport-jwt @types/bcrypt`
  - [ ] Install validation: `npm install class-validator class-transformer`
  - [ ] Install rate limiting: `npm install express-rate-limit`
  - [ ] Do NOT configure these yet — just install so Sprint 1 stories don't need a fresh install cycle

- [ ] **Task 11 — Run Jest and verify tests pass** (AC: 8)
  - [ ] Run `npm run test` — all default tests must pass with zero failures
  - [ ] Run `npm run test:cov` — confirm coverage report generates without error
  - [ ] Confirm unit tests for the exception filter (Task 4) and health controller (Task 7) pass

- [ ] **Task 12 — Environment, CI, and documentation** (AC: 10, 11)
  - [ ] Create `.env.example` with: `DATABASE_HOST`, `DATABASE_PORT`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_NAME`, `DATABASE_SCHEMA`, `JWT_SECRET`, `JWT_REFRESH_SECRET`, `PORT=3000`, `NODE_ENV=development`
  - [ ] Ensure `.env` is in `.gitignore`
  - [ ] Update `.github/workflows/ci.yml` — add a `backend` job alongside the existing `mobile` job (Node 18+, `npm ci`, `npm run lint`, `npm run test`, `npm run build`)
  - [ ] Update `README.md`: prerequisites (Node 18+, PostgreSQL 15+), setup steps, migration commands
  - [ ] Create a minimal `Dockerfile` in `field-time-api/` — even a simple multi-stage build — so Story 0-3 (Docker Compose) is not blocked

## Dev Notes

### Critical Architecture Constraints

**Initialization command (exact):**
```bash
npx @nestjs/cli@latest new field-time-api --strict
# Select: npm
```

**`synchronize: false` is NON-NEGOTIABLE** — never use `synchronize: true` in any environment. Schema changes go through migrations only. Using `synchronize: true` risks silently dropping columns/tables. This is a hard rule across all environments.

**Multi-tenancy pattern — document this in `tenant.guard.ts`:**
```
1. Request arrives with JWT containing tenant_id
2. TenantGuard validates the user belongs to that tenant_id
3. TenantService.setSchema(tenant_id) calls TypeORM DataSource.setSchema("tenant_<uuid>")
4. All subsequent queries in this request execute against the tenant-isolated schema
5. After request completes, schema is reset (request-scoped, not global)
6. No cross-tenant query leakage is possible at the SQL level
```
This story stubs steps 2–3 only. Story 2.2 wires the full flow.

**API response format — every API response must use this wrapper:**
```typescript
// Success: { data: T, meta: { timestamp: string } }
// Error:   { statusCode: number, message: string, error: string, details?: any }
```
The global exception filter (Task 4) owns the error shape. Example:
```json
{
  "statusCode": 400,
  "message": "Validation failed",
  "error": "BAD_REQUEST",
  "details": [{ "field": "email", "message": "Invalid email format" }]
}
```

**Winston logging — MUST and MUST NOT:**
```
MUST log:   method, path, statusCode, userId, tenantId, requestId, duration
MUST NOT:   passwords, tokens, API keys, raw auth request bodies, DB connection strings
```

**JSON field naming by layer (enforce from first entity):**
| Layer | Convention | Example |
|---|---|---|
| Database columns | snake_case | `user_id`, `created_at` |
| API JSON | camelCase | `userId`, `createdAt` |
| TypeORM entity | snake_case column, camelCase property | `@Column('user_id') userId: string` |

### Project Structure

`field-time-api/` is a sibling to `field-time-app/` (Story 0-1) at the monorepo root:
```
/
├── field-time-app/           ← Story 0-1 (React Native)
└── field-time-api/           ← This story (NestJS)
    ├── src/
    │   ├── app.module.ts
    │   ├── main.ts
    │   ├── common/
    │   │   └── filters/
    │   │       └── http-exception.filter.ts  ← NEW
    │   ├── config/
    │   │   ├── database.config.ts            ← NEW
    │   │   └── logger.config.ts              ← NEW
    │   ├── database/
    │   │   ├── data-source.ts                ← NEW (TypeORM CLI)
    │   │   └── migrations/                   ← NEW (empty)
    │   ├── health/
    │   │   └── health.controller.ts          ← NEW
    │   └── tenant/                           ← NEW (multi-tenancy stub)
    │       ├── tenant.module.ts
    │       ├── tenant.guard.ts
    │       └── tenant.service.ts
    ├── Dockerfile                            ← NEW (minimal, for Story 0-3)
    ├── .env.example                          ← NEW
    └── README.md                             ← UPDATE
```

**NestJS naming conventions (enforce from day one):**
- Classes: `PascalCase` — `TenantGuard`, `HttpExceptionFilter`, `HealthController`
- Folders: `kebab-case` — `job-phases/`, `work-corrections/`, `tenant/`
- Files: `kebab-case.type.ts` — `tenant.guard.ts`, `http-exception.filter.ts`
- DO NOT use: `TenantGuard.ts`, `tenant_guard.ts`, `tenantGuard.ts`

**Database naming (enforce from first migration in Story 2.1):**
- Tables: lowercase plural — `users`, `timecards`, `job_phases`
- Columns: snake_case — `user_id`, `created_at`, `is_deleted`
- Every table must have `tenant_id UUID NOT NULL` for multi-tenancy isolation
- Indexes: `idx_{table}_{column}` — `idx_users_email`

### Previous Story Intelligence (0-1)

- Node.js 18+ is the project-wide constraint — enforce in the backend CI job too
- `.env.example` pattern from Story 0-1: `.env` in `.gitignore`, `.env.example` committed
- `.github/workflows/ci.yml` was created in Story 0-1 — **UPDATE** that file (add `backend` job), do not create a new CI file
- Pin all dependency versions, no `^` or `~` in `package.json`
- A minimal `Dockerfile` here prevents Story 0-3 (Docker Compose) from being blocked

### Downstream Story Dependencies

| Story | Depends on from this story |
|---|---|
| 0-3 (Docker) | `field-time-api/Dockerfile` must exist |
| 1.1 (User Registration) | `bcrypt`, `class-validator`, `class-transformer` installed |
| 1.2 (Login) | `@nestjs/jwt`, `@nestjs/passport`, `passport-jwt` installed |
| 2.1 (Tenant Schemas) | TypeORM migrations infrastructure + `data-source.ts` |
| 2.2 (Multi-Tenant Routing) | `TenantGuard`/`TenantService` stubs |

### References

- Architecture — NestJS Starter Selection: `_bmad-output/planning-artifacts/architecture.md#NestJS Backend Starter Approach`
- Architecture — Multi-Tenancy Pattern: `_bmad-output/planning-artifacts/architecture.md#Multi-Tenancy Implementation Pattern`
- Architecture — Decision 3 (JWT): `_bmad-output/planning-artifacts/architecture.md#Decision 3`
- Architecture — Decision 5 (Logging): `_bmad-output/planning-artifacts/architecture.md#Decision 5`
- Architecture — Decision 6 (Error Handling & Rate Limiting): `_bmad-output/planning-artifacts/architecture.md#Decision 6`
- Architecture — Naming Conventions: `_bmad-output/planning-artifacts/architecture.md#Naming Patterns`
- Architecture — API Response Format: `_bmad-output/planning-artifacts/architecture.md#API Response Format Patterns`
- Epics — Story 0.2: `_bmad-output/planning-artifacts/epics.md#Story 0.2`
- Previous story: `_bmad-output/implementation-artifacts/0-1-initialize-react-native-mobile-project-with-obytes-starter.md`

## Dev Agent Record

### Agent Model Used

_To be filled by dev agent_

### Debug Log References

_To be filled by dev agent_

### Completion Notes List

_To be filled by dev agent_

### File List

_To be filled by dev agent (list all files created or modified)_
