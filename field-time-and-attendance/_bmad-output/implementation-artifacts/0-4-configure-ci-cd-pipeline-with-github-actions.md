---
story_id: "0-4"
epic: "0"
title: "Configure CI/CD Pipeline with GitHub Actions"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 0
---

# Story 0.4: Configure CI/CD Pipeline with GitHub Actions

Status: ready-for-dev

## Story

As a developer,
I want automated linting, testing, and build verification on every push and pull request,
so that broken builds and code quality issues are caught early before they reach the main branch.

## Acceptance Criteria

1. **Given** a push or pull request to any branch, **when** the GitHub Actions workflow triggers, **then** both the `mobile` and `backend` CI jobs run in parallel.

2. **Given** the `backend` CI job, **when** it runs, **then** it executes in order: `npm ci` → `npm run lint` → `npm run test` → `npm run build` — and fails fast if any step fails.

3. **Given** the `mobile` CI job, **when** it runs, **then** it executes in order: `npm ci` → `npm run lint` → `npx jest` — and fails fast if any step fails.

4. **Given** the `backend` CI job, **when** tests run, **then** a PostgreSQL 15 service container is available at `localhost:5432` with credentials matching the test environment.

5. **Given** any CI job, **when** it completes (pass or fail), **then** the total wall-clock time for both jobs (running in parallel) is under 10 minutes.

6. **Given** a CI job failure, **when** a developer reads the GitHub Actions logs, **then** the failing step, file, line number, and error message are clearly identifiable with no ambiguity.

7. **Given** the GitHub repository, **when** branch protection rules are applied to `main`, **then** all CI checks must pass before a PR can be merged — direct pushes to `main` are blocked.

8. **Given** the `backend` job, **when** tests run, **then** Jest coverage is reported but does NOT enforce a minimum threshold (threshold enforcement is deferred to post-MVP to avoid blocking development velocity).

9. **Given** the monorepo, **when** `.github/workflows/ci.yml` is inspected, **then** it is a single consolidated workflow file (not separate files per project) with clearly named jobs.

10. **Given** a developer new to the project, **when** they read `CONTRIBUTING.md`, **then** they understand: how to run CI checks locally before pushing, the branch naming convention, PR process, and what each CI job checks.

## Tasks / Subtasks

- [ ] **Task 1 — Consolidate and finalize .github/workflows/ci.yml** (AC: 1, 2, 3, 4, 9)
  - [ ] Story 0-1 created a `mobile` job and Story 0-2 added a `backend` job — verify both are present and correct in `ci.yml`
  - [ ] Set workflow triggers: `on: [push, pull_request]` targeting all branches
  - [ ] Confirm `mobile` job: `runs-on: ubuntu-latest`, Node 18+, steps: `npm ci`, `npm run lint`, `npx jest`
  - [ ] Confirm `backend` job: `runs-on: ubuntu-latest`, Node 18+, working directory `field-time-api/`
  - [ ] Backend job steps: checkout → setup Node 18 → `npm ci` → `npm run lint` → `npm run test` → `npm run build`
  - [ ] Confirm jobs run in parallel (no `needs:` dependency between `mobile` and `backend`)
  - [ ] Use `actions/checkout@v4` and `actions/setup-node@v4` (latest stable versions as of 2026)

- [ ] **Task 2 — Add PostgreSQL service container to backend job** (AC: 4)
  - [ ] Add `services:` block to the `backend` job:
    ```yaml
    services:
      postgres:
        image: postgres:15-alpine
        env:
          POSTGRES_USER: testuser
          POSTGRES_PASSWORD: testpass
          POSTGRES_DB: fieldtime_test
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    ```
  - [ ] Add test environment variables to backend job: `DATABASE_HOST: localhost`, `DATABASE_PORT: 5432`, `DATABASE_USER: testuser`, `DATABASE_PASSWORD: testpass`, `DATABASE_NAME: fieldtime_test`, `NODE_ENV: test`
  - [ ] Confirm backend tests use these env vars (TypeORM config reads from `process.env`)

- [ ] **Task 3 — Add Node.js cache for faster CI runs** (AC: 5)
  - [ ] Add `cache: 'npm'` to `actions/setup-node` step in both jobs (caches `node_modules` between runs)
  - [ ] This alone cuts `npm ci` time from ~60s to ~10s on cache hit
  - [ ] Validate: after first run, subsequent runs should be noticeably faster

- [ ] **Task 4 — Configure ESLint for both projects** (AC: 2, 3, 6)
  - [ ] Verify `field-time-api/` has `npm run lint` script: `"lint": "eslint \"{src,apps,libs,test}/**/*.ts\" --max-warnings 0"`
  - [ ] Verify `field-time-app/` has `npm run lint` script pointing to its ESLint config
  - [ ] Confirm ESLint configs use TypeScript-aware parser (`@typescript-eslint/parser`) in both projects
  - [ ] Run lint locally in both projects with zero warnings before merging this story

- [ ] **Task 5 — Verify Jest runs correctly in CI environment** (AC: 2, 3, 8)
  - [ ] Backend: confirm `npm run test` runs Jest with `--passWithNoTests` flag (avoids failing on empty test suites during early dev)
  - [ ] Backend: confirm `npm run test:cov` generates coverage report (for local use; NOT enforced in CI)
  - [ ] Mobile: confirm `npx jest` runs with `--watchAll=false` flag (required for CI — interactive watch mode hangs)
  - [ ] Add `CI=true` environment variable to both jobs (some Jest/Expo tooling behavior changes in CI mode)

- [ ] **Task 6 — Configure GitHub branch protection rules** (AC: 7)
  - [ ] Enable branch protection on `main` via GitHub Settings → Branches → Add rule:
    - Require status checks to pass before merging: check `mobile` and `backend` jobs
    - Require branches to be up to date before merging: enabled
    - Restrict who can push to `main`: prevent direct pushes
  - [ ] Document the branch protection settings in `CONTRIBUTING.md` so new contributors understand the policy
  - [ ] Note: branch protection is a manual GitHub UI step — document it but it cannot be done via `ci.yml`

- [ ] **Task 7 — Create CONTRIBUTING.md** (AC: 10)
  - [ ] Create `CONTRIBUTING.md` at the monorepo root with these sections:
    - **Branch Naming**: `feature/TAA-<story_key>-short-description`, `fix/`, `chore/`
    - **Pre-Push Checklist**: local commands to run before pushing (lint, test in both projects)
    - **CI Jobs**: description of what `mobile` and `backend` jobs check and how long they take
    - **PR Process**: create PR → CI must pass → 1 reviewer approval → squash merge → delete branch
    - **Commit Messages**: conventional commits format: `feat:`, `fix:`, `chore:`, `test:`, `docs:`
    - **Environment Setup**: refer to root `README.md` for Docker setup

- [ ] **Task 8 — Run full CI validation** (AC: 1, 5)
  - [ ] Push a test branch to GitHub and verify both CI jobs trigger
  - [ ] Confirm both jobs complete within 10 minutes total wall-clock time
  - [ ] Intentionally introduce a lint error and confirm CI fails with a clear error message
  - [ ] Fix the lint error, repush, and confirm CI passes

## Dev Notes

### Critical Architecture Constraints

**This story UPDATES an existing file — it does NOT create a new one.** Story 0-1 created `.github/workflows/ci.yml` with a `mobile` job stub. Story 0-2 added a `backend` job. This story consolidates and finalizes both jobs. Before making any changes:
1. Read the current `ci.yml` to understand what's already there
2. Only add/fix what's missing — do not rewrite working sections

**Single `ci.yml` file** — do NOT create separate workflow files per project. The architecture specifies one consolidated CI file with parallel jobs.

**`actions/setup-node@v4` with `cache: 'npm'`** is the correct pattern. Using `v3` or `v2` is outdated.

**Jest `--watchAll=false` in CI is mandatory.** Without it, Jest enters interactive watch mode and hangs indefinitely, consuming CI minutes until timeout.

**Coverage thresholds are NOT enforced in CI for MVP.** The architecture decision prioritizes development velocity. Adding `--coverage --coverageThreshold` will be deferred until post-MVP. Report coverage but don't gate on it.

### Expected ci.yml Structure

```yaml
name: CI

on:
  push:
    branches: ['**']
  pull_request:
    branches: ['**']

jobs:
  mobile:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: field-time-app
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'
          cache-dependency-path: field-time-app/package-lock.json
      - run: npm ci
      - run: npm run lint
      - run: npx jest --watchAll=false --passWithNoTests
        env:
          CI: true

  backend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: field-time-api
    services:
      postgres:
        image: postgres:15-alpine
        env:
          POSTGRES_USER: testuser
          POSTGRES_PASSWORD: testpass
          POSTGRES_DB: fieldtime_test
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    env:
      DATABASE_HOST: localhost
      DATABASE_PORT: 5432
      DATABASE_USER: testuser
      DATABASE_PASSWORD: testpass
      DATABASE_NAME: fieldtime_test
      NODE_ENV: test
      CI: true
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'
          cache-dependency-path: field-time-api/package-lock.json
      - run: npm ci
      - run: npm run lint
      - run: npm run test -- --passWithNoTests
      - run: npm run build
```

### Branch Protection Setup (Manual Step)

This cannot be automated via `ci.yml`. A developer with repository admin access must configure it once via GitHub UI:
1. Go to: Settings → Branches → Add branch protection rule
2. Branch name pattern: `main`
3. Check: "Require a pull request before merging"
4. Check: "Require status checks to pass" → add `mobile` and `backend`
5. Check: "Require branches to be up to date before merging"
6. Check: "Do not allow bypassing the above settings"

Document this in `CONTRIBUTING.md` so future admins know the intent.

### Performance Targets

| Job | Expected time (cold) | Expected time (cached) |
|---|---|---|
| `mobile` | ~4 min | ~2 min |
| `backend` | ~5 min | ~3 min |
| **Total (parallel)** | **~5 min** | **~3 min** |

If either job exceeds 8 minutes, investigate: likely `npm ci` is not caching or Jest is running without `--watchAll=false`.

### Previous Story Intelligence

**From Story 0-1 (mobile job):**
- `.github/workflows/ci.yml` was created with a `mobile` job
- Mobile project is at `field-time-app/` (relative to repo root)
- `npm run lint` and `npx jest` are already configured

**From Story 0-2 (backend job):**
- `ci.yml` was updated to add a `backend` job
- Backend project is at `field-time-api/`
- `npm run lint`, `npm run test`, `npm run build` are configured in `package.json`
- TypeORM reads database config from environment variables — CI env vars must match

**From Story 0-3 (Docker):**
- `docker-compose.yml` exists but CI does NOT use Docker Compose — it uses native GitHub Actions service containers instead
- Docker Compose is for local dev only; GitHub Actions has native service container support that is simpler and faster

### Downstream Story Dependencies

| Story | Depends on from this story |
|---|---|
| All Sprint 1+ | Working CI gates PRs, enforces code quality from first feature PR |
| 1-1 (User Registration) | Backend tests run against real PostgreSQL — same pattern extends to integration tests |
| 2-1 (DB Migrations) | CI may need `migration:run` step added when real migrations exist |

### References

- Architecture — CI/CD: `_bmad-output/planning-artifacts/architecture.md#Development Workflow`
- Story 0-1 (mobile CI stub): `_bmad-output/implementation-artifacts/0-1-initialize-react-native-mobile-project-with-obytes-starter.md`
- Story 0-2 (backend CI job): `_bmad-output/implementation-artifacts/0-2-initialize-nestjs-backend-with-multi-tenancy-foundation.md`
- Story 0-3 (Docker): `_bmad-output/implementation-artifacts/0-3-set-up-docker-development-environment.md`
- GitHub Actions docs: `actions/checkout@v4`, `actions/setup-node@v4`

## Dev Agent Record

### Agent Model Used

_To be filled by dev agent_

### Debug Log References

_To be filled by dev agent_

### Completion Notes List

_To be filled by dev agent_

### File List

_To be filled by dev agent (list all files created or modified)_
