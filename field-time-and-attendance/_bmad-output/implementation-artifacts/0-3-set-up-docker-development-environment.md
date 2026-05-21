---
story_id: "0-3"
epic: "0"
title: "Set Up Docker Development Environment"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 0
---

# Story 0.3: Set Up Docker Development Environment

Status: ready-for-dev

## Story

As a developer,
I want Docker Compose configured for local development,
so that the entire stack (mobile, API, database) runs consistently across all team machines without manual environment setup.

## Acceptance Criteria

1. **Given** both `field-time-app/` and `field-time-api/` projects are initialized, **when** `docker-compose up` is run from the monorepo root, **then** all three services (PostgreSQL, NestJS API, React Native) start in dependency order with no errors.

2. **Given** the Docker Compose stack is running, **when** the API service is inspected, **then** NestJS starts on port 3000 with hot-reload enabled — saving a `.ts` file triggers an automatic restart within 5 seconds.

3. **Given** the Docker Compose stack is running, **when** the React Native service is inspected, **then** the Expo dev server starts on port 8081 and is reachable from the host at `http://localhost:8081`.

4. **Given** the Docker Compose stack is running, **when** the PostgreSQL service is inspected, **then** it runs PostgreSQL 15+, is accessible on host port 5432, and uses a named volume (`postgres_data`) so data persists across `docker-compose down` and `docker-compose up` cycles.

5. **Given** the stack is running, **when** the NestJS API makes a database connection, **then** it connects to the `db` service at `postgres://db:5432` using credentials from the `.env` file — no hardcoded values.

6. **Given** the stack is running, **when** the mobile app makes an API call, **then** it reaches the API at `http://api:3000` (internal Docker network name) — this is the `EXPO_PUBLIC_API_URL` value used in the container.

7. **Given** any service in the stack, **when** it is inspected, **then** it runs as a non-root user and the container image uses a multi-stage build to minimize image size.

8. **Given** the Docker Compose stack, **when** `docker-compose up --build` is run from scratch, **then** the full build completes and all services reach healthy state within 90 seconds.

9. **Given** the monorepo root, **when** the project files are inspected, **then** `.dockerignore` files exist for both `field-time-api/` and `field-time-app/` and correctly exclude `node_modules`, `.env`, build artifacts, and git metadata.

10. **Given** a developer without Docker experience, **when** they read the updated `README.md`, **then** they can start the full local dev stack in under 5 minutes following the documented steps.

## Tasks / Subtasks

- [ ] **Task 1 — Create docker-compose.yml at monorepo root** (AC: 1, 4, 5, 6)
  - [ ] Create `docker-compose.yml` at repo root (sibling to `field-time-api/` and `field-time-app/`)
  - [ ] Define `db` service: image `postgres:15-alpine`, port `5432:5432`, volume `postgres_data:/var/lib/postgresql/data`, env vars `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` from `.env`
  - [ ] Define `api` service: build context `./field-time-api`, port `3000:3000`, `depends_on: [db]`, `volumes: [./field-time-api/src:/app/src]` for hot-reload, env file `./field-time-api/.env`
  - [ ] Define `app` service: build context `./field-time-app`, port `8081:8081`, `depends_on: [api]`, `volumes: [./field-time-app:/app, /app/node_modules]` for hot-reload, env file `./field-time-app/.env`
  - [ ] Define network `app-network` (bridge driver) and attach all three services
  - [ ] Add named volume `postgres_data` in top-level `volumes:` block
  - [ ] Set `EXPO_PUBLIC_API_URL=http://api:3000` in the `app` service environment

- [ ] **Task 2 — Create field-time-api/Dockerfile (multi-stage)** (AC: 2, 7, 8)
  - [ ] Stage 1 `builder`: `FROM node:18-alpine AS builder`, `WORKDIR /app`, `COPY package*.json ./`, `RUN npm ci`, `COPY . .`, `RUN npm run build`
  - [ ] Stage 2 `production`: `FROM node:18-alpine`, create non-root user `RUN addgroup -S appgroup && adduser -S appuser -G appgroup`, `WORKDIR /app`, copy `node_modules` and `dist/` from builder
  - [ ] For **development** target: use `FROM node:18-alpine`, install `nodemon`/NestJS watch, mount source volume, run `npm run start:dev`
  - [ ] Add `HEALTHCHECK --interval=10s --timeout=5s CMD wget -qO- http://localhost:3000/health || exit 1`
  - [ ] Expose port 3000, set `USER appuser` for production stage

- [ ] **Task 3 — Create field-time-app/Dockerfile** (AC: 3, 7)
  - [ ] `FROM node:18-alpine`, `WORKDIR /app`, `COPY package*.json ./`, `RUN npm ci`
  - [ ] Copy source, expose port 8081
  - [ ] CMD: `npx expo start --host 0.0.0.0` (must bind to `0.0.0.0` for Docker network access, not `localhost`)
  - [ ] Add non-root user (same pattern as API)
  - [ ] Note: React Native for iOS simulator does NOT run inside Docker — this container is for Expo web/tunnel mode in dev

- [ ] **Task 4 — Create .dockerignore files** (AC: 9)
  - [ ] Create `field-time-api/.dockerignore`: exclude `node_modules`, `dist`, `.env`, `.git`, `coverage`, `*.log`, `.DS_Store`
  - [ ] Create `field-time-app/.dockerignore`: exclude `node_modules`, `.expo`, `ios/`, `android/`, `.env`, `.git`, `coverage`, `*.log`, `.DS_Store`

- [ ] **Task 5 — Create .env.docker template** (AC: 5, 6)
  - [ ] Create `.env.docker` at repo root documenting all required env vars for Docker Compose:
    ```
    POSTGRES_USER=fieldtime
    POSTGRES_PASSWORD=changeme_dev_only
    POSTGRES_DB=fieldtime_dev
    DATABASE_HOST=db
    DATABASE_PORT=5432
    DATABASE_USER=fieldtime
    DATABASE_PASSWORD=changeme_dev_only
    DATABASE_NAME=fieldtime_dev
    ```
  - [ ] Add `.env.docker` to `.gitignore` (real values), commit `.env.docker.example` (template)
  - [ ] Document that `docker-compose.yml` uses `env_file: .env.docker` for the db service and individual `.env` files for api and app services

- [ ] **Task 6 — Verify hot-reload works for API** (AC: 2)
  - [ ] Confirm `field-time-api/package.json` has `"start:dev": "nest start --watch"` script
  - [ ] Mount `./field-time-api/src:/app/src` in the `api` compose service
  - [ ] Test: run `docker-compose up`, edit a `.ts` file in `src/`, verify NestJS logs show restart within 5 seconds

- [ ] **Task 7 — Verify service connectivity** (AC: 5, 6)
  - [ ] Run `docker-compose up`, then `docker exec <api_container> curl http://localhost:3000/health` — should return `{"status":"ok"}`
  - [ ] Run `docker exec <api_container> nc -zv db 5432` — should succeed
  - [ ] Verify API logs show successful TypeORM PostgreSQL connection on startup

- [ ] **Task 8 — Update README.md with Docker setup instructions** (AC: 10)
  - [ ] Add "Local Development with Docker" section to root `README.md`:
    - Prerequisites: Docker Desktop 4.x+, Docker Compose v2+
    - Setup steps: clone repo → copy `.env.docker.example` → `docker-compose up --build`
    - Service URLs table: API (`http://localhost:3000`), Expo (`http://localhost:8081`), DB (`localhost:5432`)
    - Common commands: `docker-compose down`, `docker-compose logs -f api`, `docker-compose exec api npm run migration:run`
    - Note about iOS simulator: must run `npx expo start` locally (not via Docker) to use iOS simulator

## Dev Notes

### Critical Architecture Constraints

**Story Dependencies — both must be complete before this story:**
- Story 0-1: `field-time-app/` with Expo/React Native project initialized
- Story 0-2: `field-time-api/Dockerfile` must exist (Story 0-2 Task 12 creates a minimal one) — this story replaces/enhances it

**Multi-stage Docker builds are REQUIRED** per architecture Decision 6. Single-stage images are not acceptable for the API service.

**Non-root user is REQUIRED** — architecture spec mandates "non-root user execution" for all Docker containers.

**Port mappings (fixed — do not change):**
| Service | Internal port | Host port |
|---|---|---|
| API (NestJS) | 3000 | 3000 |
| Expo dev server | 8081 | 8081 |
| PostgreSQL | 5432 | 5432 |

**iOS simulator does NOT work inside Docker.** React Native iOS development requires the Expo CLI running natively on macOS, connecting to a local simulator. The Docker `app` service is for:
- Expo web mode (`--web`)
- Expo tunnel mode (Expo Go on physical device via tunnel)
- Team members on Linux/Windows without macOS

For iOS simulator workflow, developers run `npx expo start` locally and point `EXPO_PUBLIC_API_URL=http://localhost:3000` in their local `.env`.

**Hot-reload for NestJS requires volume mount of `src/`** — the compiled `dist/` is NOT mounted; NestJS watch mode recompiles on save. The volume must be: `./field-time-api/src:/app/src`.

**Environment variable strategy:**
```
docker-compose.yml
  db service     → env_file: .env.docker   (DB credentials)
  api service    → env_file: ./field-time-api/.env
  app service    → env_file: ./field-time-app/.env
```
The API `.env` must have `DATABASE_HOST=db` (not `localhost`) when running inside Docker.

### Docker Compose Service Ordering

Services must start in this order (enforced via `depends_on`):
1. `db` (PostgreSQL) — no dependencies
2. `api` (NestJS) — `depends_on: [db]`
3. `app` (Expo) — `depends_on: [api]`

For production-grade readiness, use `depends_on` with `condition: service_healthy` if healthchecks are defined. For MVP dev environment, basic `depends_on` is acceptable.

### Project Structure After This Story

```
/                               ← monorepo root
├── field-time-app/             ← Story 0-1 (React Native)
│   ├── Dockerfile              ← NEW (Expo dev server)
│   └── .dockerignore           ← NEW
├── field-time-api/             ← Story 0-2 (NestJS)
│   ├── Dockerfile              ← ENHANCED (multi-stage, replaces Story 0-2 minimal)
│   └── .dockerignore           ← NEW
├── docker-compose.yml          ← NEW
├── .env.docker.example         ← NEW (committed template)
├── .env.docker                 ← NEW (gitignored, real values)
└── README.md                   ← UPDATE (Docker setup section)
```

### Previous Story Intelligence

**From Story 0-2:**
- `field-time-api/Dockerfile` was created as a minimal placeholder in Task 12 of Story 0-2. This story should enhance it to a proper multi-stage build with healthcheck.
- `.env.example` in `field-time-api/` lists all env vars the API needs — use these same vars in Docker Compose.
- TypeORM migrations can be run via `docker-compose exec api npm run migration:run`.

**From Story 0-1:**
- `field-time-app/.env.example` exists with `EXPO_PUBLIC_API_URL` — when running inside Docker, this must be `http://api:3000`. When running locally (iOS simulator), use `http://localhost:3000`.
- `npx expo start` accepts `--host 0.0.0.0` flag to bind to all interfaces inside Docker.

### Downstream Story Dependencies

| Story | Depends on from this story |
|---|---|
| 0-4 (CI/CD) | `docker-compose.yml` used to spin up PostgreSQL service for backend tests |
| 2-1 (DB Migrations) | `docker-compose exec api npm run migration:run` pattern documented |
| All Sprint 1+ | Team onboarding via Docker (consistent dev environment) |

### References

- Architecture — Docker: `_bmad-output/planning-artifacts/architecture.md#Docker`
- Architecture — Development Workflow: `_bmad-output/planning-artifacts/architecture.md#Development Workflow`
- Story 0-1: `_bmad-output/implementation-artifacts/0-1-initialize-react-native-mobile-project-with-obytes-starter.md`
- Story 0-2: `_bmad-output/implementation-artifacts/0-2-initialize-nestjs-backend-with-multi-tenancy-foundation.md`

## Dev Agent Record

### Agent Model Used

_To be filled by dev agent_

### Debug Log References

_To be filled by dev agent_

### Completion Notes List

_To be filled by dev agent_

### File List

_To be filled by dev agent (list all files created or modified)_
