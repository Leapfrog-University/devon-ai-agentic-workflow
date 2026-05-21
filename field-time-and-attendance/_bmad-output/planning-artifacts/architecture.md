---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
workflowType: 'architecture'
lastStep: 8
status: 'complete'
completedAt: '2026-05-08'
inputDocuments:
  - prd.md
  - technical-react-native-nestjs-offline-first-multi-tenant-research-2026-05-07.md
workflowType: 'architecture'
project_name: 'field-time-and-attendance'
user_name: 'Nadeeshandevon'
date: '2026-05-08'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**

The PRD defines 45 functional requirements across 7 major functional areas:

- **User Management & Authentication (FR1-FR7)**: Multi-role login (foreman, site admin, HR admin), session persistence, role-based access control
- **Timecard Data Entry (FR8-FR14)**: Matrix-style UI for recording hours across jobs, batch entry for multiple workers, submission workflow
- **Timecard Correction & Audit Trail (FR15-FR20)**: Edit capability for current and past entries, explanation notes, audit trail tracking with timestamps and user attribution
- **Admin Configuration & Job Setup (FR21-FR27)**: Job creation, work phase definition, foreman assignment, crew roster management (manual + CSV import), dynamic configuration updates
- **Offline Capability & Data Sync (FR28-FR33)**: Local caching when offline, auto-sync on connectivity restoration, last-write-wins conflict resolution, user visibility of sync status and retry capability
- **Multi-Tenancy & Data Isolation (FR34-FR36)**: Schema-based tenant separation, zero cross-tenant data access at API and database levels
- **Timecard Review & Approval Workflow (FR37-FR45)**: HR dashboard with submission status tracking, flagging anomalies, two-way communication for clarifications, batch approval, data export for payroll integration

**Non-Functional Requirements:**

26 non-functional requirements drive architectural decisions:

- **Performance (NFR1-NFR6)**: <2s app launch, <1s cell entry/save, <10s batch submit, <3s dashboard load, instant local offline saves
- **Security & Data Protection (NFR7-NFR15)**: TLS 1.2+ encryption in transit, AES-256 at rest, bcrypt/scrypt password hashing, JWT/OAuth API auth, multi-tenancy enforcement at query level, 15-minute session timeout, re-authentication gates for sensitive operations
- **Data Integrity & Reliability (NFR16-NFR20)**: Zero data loss during offline sync, atomic ACID transactions, server-side timestamp conflict resolution, automated daily backups retained 30 days
- **Data Privacy & Compliance (NFR21-NFR26)**: PII protection for employee data, privacy policy documentation, GDPR compliance with audit trails, user deletion rights, no third-party data sharing, 30-day log retention

**Scale & Complexity:**

| Aspect | Indicator |
|--------|-----------|
| **Project Complexity** | Medium-High (full-stack mobile SaaS with multi-tenant isolation) |
| **Primary Domain** | Mobile SaaS (iOS/iPad focus, Android deferred) |
| **User Roles** | 3 distinct roles with different permission levels (foreman, site admin, HR admin) |
| **Data Entities** | ~10 core entities (users, jobs, work phases, crew rosters, timecards, corrections, approvals, audit logs, tenants, sessions) |
| **Estimated Architectural Components** | ~12-15 major components |
| **MVP Timeline** | 4-6 months with 3-4 full-stack developers |

### Technical Constraints & Dependencies

**Platform Constraints:**
- iOS 14+ minimum (aligns with React Native compatibility)
- iPad landscape orientation primary (iPad-optimized layout)
- iPhone portrait secondary (personal device support)
- iOS-only MVP (Android deferred to post-MVP phase)
- No device features required for MVP (camera, GPS, biometric deferred)
- React Native 0.84+ with New Architecture (production-ready performance)

**Data & Integration Constraints:**
- No external integrations in MVP (standalone system)
- Future integration pathway: payroll system connections (ADP, Gusto, Rippling) designed for in post-MVP phases
- Schema-based multi-tenancy with TypeORM (scales to dozens of tenants pre-MVP)
- Offline-lite strategy: handles brief connectivity loss, not multi-day offline workflows (extended offline deferred to Phase 2)

**Architecture Stack (from technical research validation):**
- **Mobile Frontend**: React Native 0.84+ (New Architecture), Zustand + React Query for state management, React Navigation 7.x
- **Mobile Storage**: WatermelonDB + SQLite for offline-first sync
- **Secure Storage**: react-native-keychain for JWT/credentials (Keychain on iOS, Keystore on Android)
- **Backend API**: NestJS 11+ with TypeORM
- **Database**: PostgreSQL 15+ with schema-based multi-tenancy (one schema per tenant)
- **Sync Strategy**: Outbox pattern + last-write-wins for conflict resolution
- **Deployment**: Docker multi-stage builds, Docker Compose for local development

### Cross-Cutting Concerns Identified

These concerns affect multiple architectural layers and components:

1. **Multi-Tenant Data Isolation** — Every data access pattern (API query, mobile state, database operation) must enforce tenant boundaries. No queries should be possible without explicit tenant_id validation.

2. **Offline-First Sync** — Affects the entire data layer: mobile storage engine (WatermelonDB), sync queue management (outbox pattern), conflict resolution (last-write-wins), and API sync endpoints. All CRUD operations must support async queueing.

3. **Audit Trails & Compliance** — Every mutation (entry, correction, approval) must be timestamped, attributed to a user, and stored in audit tables. Impacts data schema, API logging, mobile event tracking.

4. **Authentication & Authorization** — Multi-layer enforcement: JWT/OAuth at API gateway, NestJS guards per route, TypeORM schema switching per request, mobile session management with secure credential storage.

5. **Performance Optimization** — Touch targets (44x44pt minimum for outdoor use), UI rendering efficiency, network request batching during sync, database query optimization for schema-based tenancy.

6. **Data Integrity Under Failure Scenarios** — Graceful handling of network interruptions, partial sync failures, duplicate prevention during retry, atomic multi-record transactions for approval workflows.

### Architectural Implications Summary

The architecture must be designed to handle:
- **Strict multi-tenancy enforcement** at every layer (critical for data security)
- **Reliable offline-first sync** with guaranteed data delivery (critical for field usage)
- **Three-tier RBAC** (foreman, site admin, HR admin) with permission enforcement
- **Audit-trail-first data model** (compliance requirement)
- **High-performance mobile UI** (outdoor use, large touch targets)
- **Security-first API design** (encryption, session management, re-authentication)

These architectural decisions will establish the patterns that implementation agents must follow consistently.

## Starter Template Selection

### Primary Technology Domains

**1. Mobile Frontend:** React Native + Expo (iOS/iPad primary, Android future)  
**2. Backend API:** NestJS 11+ + PostgreSQL (schema-based multi-tenancy)

### React Native/Expo Starter Evaluation

Three production-ready options were evaluated for the mobile frontend:

| Option | Characteristics | Best For |
|--------|---|---|
| **Official `create-expo-app`** | Minimal, bare-bones TypeScript setup | Quick prototyping, maximum flexibility |
| **Obytes Starter** | Structured, production patterns, fully configured | Team projects, best practices, MVP velocity |
| **RNCopilot** | Feature-rich UI components, AI-integrated, 33 components | Developer productivity, AI-assisted development |

**Selected: Obytes Starter**

**Rationale:** Provides structured project organization, TypeScript strict mode, proven patterns for team collaboration, offline-ready architecture (React Query), and minimal opinionation that allows our multi-tenant and offline-first patterns to coexist. TailwindCSS responsive design supports iPad landscape and iPhone portrait requirements. Includes EAS Build configuration for iOS App Store deployment.

**Initialization Command:**
```bash
npx create-expo-app field-time-app --template
# Select: "obytes template" from interactive menu
```

**Architectural Decisions Provided:**

- **Language & Runtime:** TypeScript strict mode, Node.js 18+
- **Routing:** expo-router with file-based routing and type safety
- **State Management:** Zustand for global state, React Query for server state with persistence
- **Styling:** TailwindCSS with responsive breakpoints (iPad/iPhone support)
- **Forms:** React Hook Form (admin config workflow, approval comments)
- **Testing:** Jest for unit tests, Detox for E2E mobile testing
- **Build & Deployment:** EAS Build pre-configured for iOS, GitHub Actions CI/CD
- **Development Workflow:** Husky pre-commit hooks, ESLint, Prettier, environment configuration

### NestJS Backend Starter Approach

The backend combines the official NestJS TypeScript starter with schema-based multi-tenancy patterns validated in 2025-2026 production systems.

**Selected: NestJS Official TypeScript Starter + Schema-Based Multi-Tenancy Pattern**

**Rationale:** Official starter provides clean modular architecture, TypeORM integration, and production-grade development tooling. Schema-based multi-tenancy (vs. row-level security) provides database-level isolation appropriate for dozens of mid-market tenants, aligns with research validation, and prevents cross-tenant data leakage at the SQL level.

**Initialization Command:**
```bash
npx @nestjs/cli@latest new field-time-api
# Or clone official template:
git clone https://github.com/nestjs/typescript-starter field-time-api
```

**Architectural Decisions Provided:**

- **Language & Runtime:** TypeScript strict mode, Node.js 18+, production-grade error handling
- **Framework Structure:** Modular NestJS architecture (feature-based organization), dependency injection
- **Database:** TypeORM ORM with PostgreSQL connection pooling
- **Multi-Tenancy:** Schema-based isolation with TypeORM dynamic schema switching per request
  - NestJS guards validate user → tenant relationship before schema access
  - All queries execute against tenant-specific schema (database-level isolation)
  - Migrations tracked in public schema, applied to all tenant schemas
- **Authentication:** JWT-based with guards for API protection
- **Configuration:** Environment-based secrets management (.env files)
- **Logging:** Winston logger with structured JSON output (CloudWatch/Datadog compatible)
- **Testing:** Jest unit testing, e2e testing framework pre-configured
- **Docker:** Multi-stage builds, non-root user execution, health checks
- **Development Workflow:** ESLint, Prettier, pre-commit hooks, GitHub Actions CI/CD

### Multi-Tenancy Implementation Pattern

Schema-based multi-tenancy workflow:
```
1. Request arrives with JWT containing tenant_id
2. NestJS TenantGuard validates user belongs to tenant
3. TypeORM connection.setSchema() switches to schema (e.g., "tenant_12345")
4. All subsequent queries run against isolated schema
5. Database enforces tenant data isolation at SQL level
6. No possibility of cross-tenant query leakage
```

Benefits:
- ✅ Strongest isolation (database-level, not application-level)
- ✅ Scales to 50-100+ tenant schemas with minimal overhead
- ✅ Clear per-tenant backup/restore capability
- ✅ Simple mental model for developers
- ✅ TypeORM migrations seamlessly support multi-schema management

### Offline-First Sync Foundation

Both starters provide patterns supporting offline-first architecture:

**Mobile:** React Query's offline persistence, local optimistic updates, background sync queues  
**Backend:** Stateless API with idempotent endpoints (last-write-wins timestamps), conflict-free sync endpoints

### Summary: Starter Selection Impact

These starters establish the foundational project structure, tooling, and architectural patterns that implementation teams will follow consistently throughout the MVP. The selections prioritize:
- Production-readiness (both starters used in shipping SaaS applications)
- Type safety (TypeScript strict mode throughout)
- Scalability (schema-based multi-tenancy handles growth without architecture change)
- Team development (structured patterns, clear separation of concerns)
- Deployment-ready (Docker, EAS, GitHub Actions pre-configured)

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**
1. API Design Pattern: REST
2. Offline-First Sync: WatermelonDB + sync API endpoints
3. API Authentication: JWT + Refresh Token

**Important Decisions (Shape Architecture):**
4. Database Caching: App-level caching only
5. Logging & Monitoring: Plain structured JSON logs for MVP
6. Error Handling & Rate Limiting: Standard NestJS + simple rate limiting
7. Data Validation: Mobile + Backend validation (defense in depth)

### Decision 1: API Design Pattern — REST

**Decision:** Use REST API architecture.

**Rationale:**
- Standard NestJS pattern (no additional framework learning)
- Straightforward for CRUD operations (timecard entry, job management, approvals)
- Well-established patterns for mobile-to-backend communication
- No over-fetching or under-fetching issues for the MVP use case
- Clear resource hierarchy (users, jobs, timecards, approvals)

**Implementation:**
- NestJS Controllers with explicit GET, POST, PUT, DELETE endpoints
- Consistent JSON request/response format
- HTTP status codes for error reporting (400, 401, 403, 404, 500, etc.)
- OpenAPI/Swagger documentation for API contracts

**Affected Components:**
- Mobile API service layer (REST client calls)
- Backend API controllers and DTOs
- API documentation and testing

---

### Decision 2: Offline-First Sync Architecture — WatermelonDB

**Decision:** Use WatermelonDB for local mobile storage with sync API endpoints.

**Rationale:**
- Validated in technical research as production-ready for field apps
- Designed for 50k+ local records (scales beyond MVP)
- Built-in sync adapters and conflict resolution patterns
- Fast cold starts (single file vs multiple AsyncStorage lookups)
- Battle-tested in shipping mobile SaaS applications
- Supports complex offline workflows required by field foremen

**Sync Pattern:**
1. All mutations write to local WatermelonDB first (optimistic updates)
2. Background sync process batches changes and sends to backend
3. Backend merges changes using server-side timestamps (last-write-wins)
4. Conflict resolution uses timestamps (newer always wins)
5. Tombstones for soft deletes (never truly delete, mark deleted instead)
6. User sees sync status indicator (syncing, synced, sync error, retry)

**Outbox Pattern for Reliability:**
- Every local change stored as durable event in WatermelonDB outbox
- Sync process guarantees eventual delivery (no data loss)
- Server-side deduplication prevents duplicate entries on retry

**Affected Components:**
- Mobile: WatermelonDB setup, collections for users, jobs, timecards, corrections, approvals
- Backend: Sync endpoints for push and pull operations
- State Management: React Query handles offline queue + background sync coordination

---

### Decision 3: API Authentication — JWT + Refresh Token

**Decision:** Use JWT (JSON Web Tokens) with separate short-lived access tokens and long-lived refresh tokens.

**Token Strategy:**
- **AccessToken:** 15-minute expiration, stored in React Context (memory only, lost on app exit)
- **RefreshToken:** 7-day expiration, stored in secure storage (react-native-keychain on iOS/Android)

**Authentication Flow:**
1. Mobile user logs in with email/password
2. Backend validates credentials, issues AccessToken + RefreshToken
3. Mobile stores AccessToken in memory (React Query context), RefreshToken in keychain
4. Mobile includes AccessToken in Authorization header for API requests: `Authorization: Bearer <accessToken>`
5. When AccessToken expires (401 response), use RefreshToken to get new AccessToken
6. Backend RefreshToken endpoint validates RefreshToken, issues new AccessToken
7. On logout: clear both tokens (memory + keychain)

**Security Implications:**
- AccessToken in memory: lost on app exit, prevents stolen token from being used indefinitely
- RefreshToken in keychain: platform-level encryption, can't be accessed by other apps
- No sensitive data in JWT payload (only user_id, tenant_id, roles)
- Backend validates token signature on every request

**Session Management:**
- No server-side sessions (stateless API, scales horizontally)
- Token revocation handled via blacklist (optional, can be added if needed)
- Re-authentication required for sensitive operations (approvals, exports)

**Affected Components:**
- Mobile: AuthService handles login, token refresh, logout; secure storage via react-native-keychain
- Backend: JwtStrategy in NestJS, refresh endpoint, API guards validate token
- API: Every protected endpoint checks Authorization header

---

### Decision 4: Database Caching — App-Level Only

**Decision:** Use application-level caching for MVP (no Redis).

**Caching Strategy:**

**Mobile Caching (React Query):**
- Crew roster: 5-minute TTL (changes infrequently, re-fetch when offline sync completes)
- Jobs & work phases: 5-minute TTL (stable during foreman's work day)
- User profile: 15-minute TTL
- Local WatermelonDB acts as offline cache (persistent across app exits)

**Backend Caching (In-Memory):**
- Node.js in-memory Map/Set for hot data (crew rosters, job lists)
- Cache invalidation on database mutations (update cache when data changes)
- No distributed cache (single backend instance for MVP)

**Rationale for MVP:**
- Job and crew data is small (<1MB for typical site)
- Changes infrequently (admin updates rosters once per week)
- Latency not critical (foreman's primary use is time entry, not data lookup)
- Simpler operational complexity (no Redis cluster to manage)
- Lower infrastructure cost

**Future Scaling (Phase 2):**
If latency becomes an issue or concurrent users spike:
- Add Redis for distributed caching across multiple backend instances
- Implement cache invalidation via pub/sub (e.g., Redis Streams)
- Cache warm-up on app launch

**Affected Components:**
- Mobile: React Query staleTime/cacheTime configuration
- Backend: Simple in-memory cache with TTL management
- No external cache infrastructure required for MVP

---

### Decision 5: Logging & Monitoring — Plain Structured JSON Logs for MVP

**Decision:** Use structured JSON logs written to stdout/files for MVP. Upgrade to centralized logging in Phase 2.

**Logging Setup:**

**Backend Logging (NestJS + Winston):**
- Winston logger configured in NestJS (included in NestJS starter)
- JSON format: `{ timestamp, level, message, context, userId, tenantId, requestId, ... }`
- Levels: error, warn, info, debug
- Destination: stdout (+ file rotation if deployed on single instance)

**Log Retention:**
- Development: Last 7 days of logs
- Production: Last 30 days of logs (rotated daily)
- Critical errors: Retained longer for post-mortems

**What Gets Logged:**
- API requests: method, path, statusCode, responseTime, userId, tenantId
- Database operations: query type, execution time, affected rows
- Authentication events: login, token refresh, logout, failed auth
- Data mutations: create/update/delete operations with before/after values
- Errors: stack traces, context, affected user/tenant
- Multi-tenancy events: schema switch, tenant validation

**What NOT Logged (PII Protection):**
- Passwords, tokens, API keys, credentials
- Employee wage/hour data in logs
- Sensitive personal information
- Raw request/response bodies for sensitive endpoints

**Mobile Logging (Client-Side):**
- Minimal client-side logging (auth errors, sync failures)
- No PII in mobile logs
- Errors sent to backend for aggregation

**Phase 2+ Enhancements:**
- CloudWatch integration (if on AWS) or similar
- Datadog/New Relic for APM (application performance monitoring)
- Alerting for critical errors (email, Slack)
- Log analysis for usage patterns

**Affected Components:**
- Backend: Winston logger across all NestJS modules
- DevOps: Log rotation and retention policies
- Monitoring: Manual log review for MVP, automated alerts in Phase 2

---

### Decision 6: Error Handling & Rate Limiting — Standard NestJS Pattern

**Decision:** Use NestJS global exception handling with simple IP-based rate limiting for MVP.

**Error Handling Strategy:**

**NestJS Global Exception Filter:**
All exceptions caught and formatted as JSON:
```json
{
  "statusCode": 400,
  "message": "Validation failed",
  "error": "Bad Request",
  "details": [...]
}
```

**HTTP Status Codes:**
- 200 OK: Success
- 201 Created: Resource created
- 400 Bad Request: Invalid input (validation failed)
- 401 Unauthorized: Missing/invalid auth token
- 403 Forbidden: User lacks permission for resource/tenant
- 404 Not Found: Resource not found
- 409 Conflict: Data conflict (e.g., duplicate entry, offline sync conflict)
- 422 Unprocessable Entity: Request valid but operation failed (e.g., business logic error)
- 500 Internal Server Error: Unexpected error
- 503 Service Unavailable: Database down, etc.

**Error Response Format:**
```json
{
  "statusCode": 422,
  "message": "Timecard entry conflict",
  "error": "CONFLICT_RESOLUTION_FAILED",
  "data": {
    "conflictType": "duplicate_entry",
    "detail": "Timecard for Jose on Job A for 2026-05-08 already exists"
  }
}
```

**Rate Limiting Strategy:**

**Simple IP-Based Rate Limiting:**
- Limit: 100 requests per minute per IP
- Applied to all endpoints (no exceptions)
- Returns 429 Too Many Requests when exceeded
- Implemented via express-rate-limit middleware

**Future Enhancements (Phase 2):**
- Per-user rate limiting (based on JWT user_id)
- Per-tenant rate limiting (prevent one tenant from DoS-ing others)
- Redis-backed rate limiting for distributed backend
- Graduated limits (higher limits for premium customers)

**DDoS Protection:**
- Rely on cloud provider (AWS Shield, Cloudflare, etc.)
- No special MVP implementation needed

**Affected Components:**
- Backend: Global exception filter, rate limit middleware
- Mobile: Handle 429 responses with exponential backoff
- API Contracts: Consistent error format across all endpoints

---

### Decision 7: Data Validation — Defense in Depth

**Decision:** Validate data in both mobile app and backend API (never trust client).

**Mobile-Side Validation (React Hook Form + Zod):**
- Validates user input before API submission (UX feedback)
- Runs before API call (fast feedback, offline support)
- Rules: required fields, email format, number ranges, string lengths
- Error messages shown inline (better UX than API errors)

**Example - Time Entry Validation:**
```typescript
const timeSchema = z.object({
  workerId: z.string().min(1, "Worker required"),
  jobId: z.string().min(1, "Job required"),
  hours: z.number()
    .min(0, "Hours cannot be negative")
    .max(24, "Hours cannot exceed 24")
    .refine(h => h > 0 || h === 0, "Valid hour entry required"),
});
```

**Backend-Side Validation (NestJS Class Validators + Pipes):**
- Validates ALL incoming API requests (security gate)
- Rejects malformed requests before business logic
- Rules: type checking, format validation, range validation, business rules
- Returns 400 Bad Request with detailed error messages

**Example - Timecard DTO:**
```typescript
export class CreateTimecardDto {
  @IsUUID() workerId: string;
  @IsUUID() jobId: string;
  @IsNumber() @Min(0) @Max(24) hours: number;
  @IsDate() @MaxDate(new Date()) entryDate: Date;
  @IsOptional() @IsString() @MaxLength(500) notes?: string;
}
```

**Business Logic Validation (Backend):**
- Worker belongs to assigned foreman
- Job belongs to user's tenant
- Timecard date not too far in past (prevent spam entries)
- No duplicate entries for same worker/job/date
- Offline sync deduplication (prevent duplicates on retry)

**Rationale:**
- Mobile validation improves UX (instant feedback, offline capability)
- Backend validation ensures data integrity and security (defend against API abuse)
- Both layers together prevent bad data from reaching database

**Affected Components:**
- Mobile: React Hook Form + Zod schemas
- Backend: NestJS DTOs + class-validator + custom validators
- API Contracts: Clear validation error responses

---

### Decision Impact & Implementation Sequence

**Architectural Implications:**

1. **REST + JWT + Validation:** Clear, stateless API with security at every layer
2. **WatermelonDB:** Offline app possible, but sync must be reliable (critical for field use)
3. **App-level Caching:** Simpler ops, but performance depends on app-level caching strategy
4. **Plain Logs:** Operational oversight until Phase 2, monitoring must be manual
5. **NestJS Exception Handling:** Consistent error contract across all endpoints, rate limiting prevents abuse

**Cross-Component Dependencies:**

- **Authentication ↔ API Security:** JWT validation guards protect all REST endpoints
- **Offline Sync ↔ Conflict Resolution:** WatermelonDB sync must handle last-write-wins correctly
- **Multi-Tenancy ↔ Validation:** Every validation must check tenant boundaries (user can only access own tenant)
- **Error Handling ↔ Mobile UX:** Mobile must interpret API errors and show user-friendly messages
- **Logging ↔ Debugging:** Plain logs must be detailed enough for troubleshooting offline sync issues

**Implementation Order:**

1. **Phase 1 (MVP):** REST API + JWT auth + WatermelonDB sync + simple validation
2. **Phase 1.5:** Testing (Jest unit tests, Detox E2E tests, integration tests)
3. **Phase 2:** Monitoring (CloudWatch/Datadog), advanced rate limiting, enhanced logging
4. **Phase 2+:** Redis caching, distributed backend scaling, advanced conflict resolution

These decisions establish the foundation for consistent implementation across all development teams and AI agents.

## Implementation Patterns & Consistency Rules

### Critical Conflict Points Identified

Different AI agents and development teams could make conflicting choices in 60+ areas. These patterns prevent conflicts in the top priority areas:

---

### **Naming Patterns**

#### Database Naming Conventions

**Tables:** lowercase, plural
```sql
CREATE TABLE users (...)        -- ✅ Correct
CREATE TABLE timecards (...)    -- ✅ Correct
CREATE TABLE job_phases (...)   -- ✅ Correct
CREATE TABLE work_corrections (...)  -- ✅ Correct
-- ❌ DO NOT: Users, Timecard, JobPhase, workCorrection
```

**Columns:** lowercase, snake_case
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  user_id UUID,             -- ✅ Foreign key: {entity}_id
  created_at TIMESTAMP,     -- ✅ Timestamps: created_at, updated_at, synced_at
  is_deleted BOOLEAN,       -- ✅ Booleans: is_{property}
  tenant_id UUID            -- ✅ Multi-tenancy: tenant_id on every table
)
-- ❌ DO NOT: userId, createdAt, isDeleted (wrong case)
```

**Foreign Keys:** `{entity}_id` format
```sql
user_id, job_id, tenant_id, work_correction_id  -- ✅ Correct
-- ❌ DO NOT: fk_user, user_fk, UserID
```

**Indexes:** `idx_{table}_{column}` format
```sql
CREATE INDEX idx_timecards_user_id ON timecards(user_id);
CREATE INDEX idx_timecards_tenant_id ON timecards(tenant_id);
CREATE INDEX idx_users_email ON users(email);
-- ✅ Clearly identifies table and column
```

#### API Naming Conventions

**Endpoints:** lowercase, plural, resource-focused
```
GET    /users                 -- ✅ List users
POST   /users                 -- ✅ Create user
GET    /users/:id             -- ✅ Get user by ID
PUT    /users/:id             -- ✅ Update user
DELETE /users/:id             -- ✅ Delete user

GET    /timecards             -- ✅ List timecards
POST   /timecards             -- ✅ Create timecard
GET    /timecards/:id         -- ✅ Get timecard
PUT    /timecards/:id         -- ✅ Update timecard (correction)
DELETE /timecards/:id         -- ✅ Delete timecard

POST   /timecards/:id/approve -- ✅ Action endpoint (verb after resource)
POST   /timecards/:id/flag    -- ✅ Action endpoint

-- ❌ DO NOT: /user, /TimeCards, /get_user, /createTimecard
```

**Route Parameters:** `:id` format
```
GET /users/:id              -- ✅ Correct
GET /timecards/:id          -- ✅ Correct
GET /jobs/:jobId/phases/:phaseId  -- ✅ Nested resources
-- ❌ DO NOT: {id}, :userId (just :id is sufficient)
```

**Query Parameters:** camelCase
```
GET /timecards?createdAfter=2026-05-01     -- ✅ camelCase
GET /timecards?includeArchived=true        -- ✅ camelCase
GET /users?sortBy=createdAt&order=desc     -- ✅ camelCase
-- ❌ DO NOT: created_after, include_archived, sort_by
```

**Request/Response Headers:** X-Prefixed or standard
```
Authorization: Bearer {token}              -- ✅ Standard
X-Request-ID: 550e8400-e29b-41d4-a716-446655440000  -- ✅ Correlation ID
X-Tenant-ID: tenant_123                    -- ✅ Custom tenant header
-- ❌ DO NOT: X_Tenant_ID, Tenant-Id, x-request-id (inconsistent casing)
```

#### Code Naming Conventions

**React Components:** PascalCase
```typescript
// ✅ Correct
export const UserCard = ({ user }: Props) => { ... }
export const TimeEntryForm = ({ onSubmit }: Props) => { ... }
export const ApprovalDashboard = () => { ... }

// ❌ DO NOT:
export const userCard = () => { ... }
export const user_card = () => { ... }
export const User_Card = () => { ... }
```

**Component Files:** Match component name, PascalCase
```
src/features/user/components/UserCard.tsx          -- ✅ Correct
src/features/user/components/UserProfile.tsx       -- ✅ Correct
-- ❌ DO NOT: user-card.tsx, user_card.tsx, userCard.tsx
```

**Non-Component Functions & Services:** camelCase
```typescript
// ✅ Correct
const timecardService = { ... }
const getUserById = (id: string) => { ... }
const formatTimecard = (tc: Timecard) => { ... }

// ❌ DO NOT: TimecardService, get_user_by_id, FormatTimecard
```

**Variables & Function Parameters:** camelCase
```typescript
// ✅ Correct
const userId = "user_123"
const createdAt = new Date()
const forceRefresh = true

// ❌ DO NOT: user_id, created_at, force_refresh (in JavaScript)
```

**NestJS Modules & Classes:** PascalCase
```typescript
// ✅ Correct
@Module({ ... })
export class TimecardModule { ... }

export class TimecardService { ... }

@Controller('timecards')
export class TimecardController { ... }

// ❌ DO NOT: timecardModule, timecard_service, timecard-controller
```

**NestJS Folder Names:** kebab-case
```
src/
  users/              -- ✅ kebab-case
  timecards/          -- ✅ kebab-case
  job-phases/         -- ✅ kebab-case
  work-corrections/   -- ✅ kebab-case
-- ❌ DO NOT: Users/, Timecards/, JobPhases/
```

---

### **API Response Format Patterns**

#### Successful Responses (2xx)

All successful responses follow this wrapper format:

```json
{
  "data": {
    "id": "user_123",
    "name": "Marcus",
    "email": "marcus@example.com",
    "createdAt": "2026-05-08T14:32:00Z"
  },
  "meta": {
    "timestamp": "2026-05-08T14:32:00Z"
  }
}
```

**Rules:**
- ✅ All responses wrapped in `{data, meta}`
- ✅ Single resource: `data` is an object
- ✅ Multiple resources: `data` is an array
- ✅ Timestamps always ISO 8601 format

```typescript
// List Response (array in data)
{
  "data": [
    { "id": "t_1", "hours": 8, ... },
    { "id": "t_2", "hours": 7, ... }
  ],
  "meta": { "timestamp": "2026-05-08T14:32:00Z" }
}

// Paginated Response (meta includes pagination)
{
  "data": [ ... ],
  "meta": {
    "timestamp": "2026-05-08T14:32:00Z",
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 150,
      "pages": 8
    }
  }
}
```

#### Error Responses (4xx, 5xx)

All error responses follow this format:

```json
{
  "statusCode": 400,
  "message": "Validation failed",
  "error": "BAD_REQUEST",
  "details": [
    {
      "field": "hours",
      "message": "Hours must be between 0 and 24"
    }
  ]
}
```

**Error Code Mapping:**

| HTTP Status | Error Code | When to Use |
|---|---|---|
| 400 | BAD_REQUEST | Invalid input, validation failed |
| 401 | UNAUTHORIZED | Missing/invalid token, expired session |
| 403 | FORBIDDEN | User lacks permission for this resource or tenant |
| 404 | NOT_FOUND | Resource doesn't exist |
| 409 | CONFLICT | Data conflict (duplicate, offline sync conflict) |
| 422 | UNPROCESSABLE_ENTITY | Request valid but operation failed (business logic) |
| 429 | RATE_LIMITED | Too many requests |
| 500 | INTERNAL_SERVER_ERROR | Unexpected server error |

**Examples:**

```json
// Validation Error
{
  "statusCode": 400,
  "message": "Validation failed",
  "error": "BAD_REQUEST",
  "details": [
    { "field": "hours", "message": "Hours must be 0-24" },
    { "field": "jobId", "message": "Job not found" }
  ]
}

// Authorization Error
{
  "statusCode": 403,
  "message": "User cannot access this resource",
  "error": "FORBIDDEN",
  "details": { "reason": "User not assigned to this job" }
}

// Conflict Error (Offline Sync)
{
  "statusCode": 409,
  "message": "Timecard entry already exists",
  "error": "CONFLICT",
  "details": {
    "conflictType": "DUPLICATE_ENTRY",
    "existingId": "tc_456",
    "detail": "Timecard for Jose on Job A for 2026-05-08 already synced"
  }
}
```

---

### **JSON Field Naming Convention**

**Database vs API vs Mobile:**

| Layer | Convention | Example |
|---|---|---|
| **Database** | snake_case | `user_id`, `created_at`, `is_deleted` |
| **API JSON** | camelCase | `userId`, `createdAt`, `isDeleted` |
| **Mobile State** | camelCase | `user.userId`, `user.createdAt` |

**Auto-Conversion (Backend Responsibility):**

TypeORM + class-transformer automatically convert:
```typescript
// Database: user_id, created_at, is_deleted
// ↓ (TypeORM + class-transformer)
// API Response: { userId, createdAt, isDeleted }

@Entity('users')
export class User {
  @Column('uuid')
  id: string;

  @Column('uuid')
  user_id: string;          // Database column: user_id

  @Column('timestamp')
  created_at: Date;         // Database column: created_at

  @Column('boolean')
  is_deleted: boolean;      // Database column: is_deleted
}

// When serialized to JSON:
// { "id": "...", "userId": "...", "createdAt": "...", "isDeleted": ... }
```

**Mobile receives camelCase and uses it directly:**
```typescript
// Mobile response handling
const timecard = {
  id: "tc_123",
  userId: "u_456",           // ✅ camelCase from API
  createdAt: "2026-05-08T14:32:00Z",  // ✅ camelCase
  isDeleted: false           // ✅ camelCase
}

// Mobile uses camelCase in state
const [user, setUser] = useState({
  userId: "",
  createdAt: "",
  isDeleted: false
})
```

---

### **Error Handling Patterns**

#### Exception Types by Category

**Validation Errors (400 Bad Request):**
```typescript
// ✅ Correct
throw new BadRequestException({
  error: 'VALIDATION_FAILED',
  details: [
    { field: 'hours', message: 'Hours must be between 0 and 24' },
    { field: 'jobId', message: 'Job ID is required' }
  ]
});
```

**Authentication Errors (401 Unauthorized):**
```typescript
// ✅ Correct - Invalid token or expired
throw new UnauthorizedException('Invalid credentials or token expired');

// ✅ Correct - Missing token
throw new UnauthorizedException('Authorization header missing');
```

**Permission Errors (403 Forbidden):**
```typescript
// ✅ Correct - User lacks permission
throw new ForbiddenException('User cannot access this tenant');

// ✅ Correct - Multi-tenancy violation
throw new ForbiddenException('User not assigned to this job');
```

**Not Found (404 Not Found):**
```typescript
// ✅ Correct
throw new NotFoundException('Timecard not found for this user');

// ✅ Correct - with context
throw new NotFoundException({
  error: 'RESOURCE_NOT_FOUND',
  detail: 'Job with ID job_123 not found in tenant tenant_456'
});
```

**Conflict Errors (409 Conflict - Offline Sync):**
```typescript
// ✅ Correct - Duplicate entry during sync
throw new ConflictException({
  error: 'SYNC_CONFLICT',
  detail: 'Timecard entry already exists for Jose on Job A for 2026-05-08',
  conflictId: 'tc_789'
});
```

**Server Errors (500 Internal Server Error):**
```typescript
// ✅ Correct - Log details, return generic message
console.error('Database connection failed:', error);
throw new InternalServerErrorException('An unexpected error occurred. Please try again.');
// ❌ DO NOT: throw new InternalServerErrorException(error.message);
// Never expose database details, file paths, or internal errors to client
```

#### What Gets Logged

**MUST Log:**
- ✅ API requests: `{ method, path, statusCode, userId, tenantId, duration }`
- ✅ Database operations: `{ query, tenant_schema, execution_time }`
- ✅ Authentication events: `{ action: "login", userId, timestamp, success }`
- ✅ Errors: `{ message, stack, context, userId, tenantId }`
- ✅ Multi-tenancy: `{ action: "schema_switch", tenant_id, timestamp }`

**MUST NOT Log:**
- ❌ Passwords, tokens, API keys
- ❌ Employee wage/hour data
- ❌ Sensitive personal information
- ❌ Raw request/response bodies for auth endpoints
- ❌ Database connection strings

**Log Format (Winston JSON):**
```json
{
  "timestamp": "2026-05-08T14:32:00Z",
  "level": "info",
  "message": "Timecard created",
  "context": "TimecardService",
  "userId": "user_123",
  "tenantId": "tenant_456",
  "requestId": "550e8400-e29b-41d4-a716-446655440000",
  "data": {
    "timecardId": "tc_789",
    "workerId": "worker_123"
  }
}
```

---

### **State Management Patterns (Mobile)**

#### Zustand Global State

**User Authentication & Profile:**
```typescript
// ✅ Correct - Single source of truth for auth
interface AuthStore {
  user: User | null;
  accessToken: string | null;
  refreshToken: string | null;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  refreshAuthToken: () => Promise<void>;
}

const useAuthStore = create<AuthStore>((set) => ({
  user: null,
  accessToken: null,
  refreshToken: null,
  isAuthenticated: false,
  login: async (email, password) => { ... },
  logout: () => { ... },
  refreshAuthToken: async () => { ... }
}));
```

**UI State (Theme, Language, etc):**
```typescript
// ✅ Correct - Separate store for UI
interface UIStore {
  theme: 'light' | 'dark';
  language: string;
  isLoading: boolean;
  notification: Notification | null;
  setTheme: (theme: 'light' | 'dark') => void;
  setLanguage: (lang: string) => void;
  showNotification: (notification: Notification) => void;
}

const useUIStore = create<UIStore>((set) => ({
  theme: 'light',
  language: 'en',
  isLoading: false,
  notification: null,
  // ... actions
}));
```

**Tenant Context:**
```typescript
// ✅ Correct - Current tenant for multi-tenancy
interface TenantStore {
  currentTenant: Tenant | null;
  setCurrentTenant: (tenant: Tenant) => void;
}

const useTenantStore = create<TenantStore>((set) => ({
  currentTenant: null,
  setCurrentTenant: (tenant) => set({ currentTenant: tenant })
}));
```

#### React Query Server State

**Configuration:**
```typescript
// ✅ Correct cache times
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5,        // 5 minutes
      cacheTime: 1000 * 60 * 10,       // 10 minutes
      retry: 2,                         // Retry failed queries twice
      retryDelay: (attempt) => Math.min(1000 * 2 ** attempt, 30000), // Exponential backoff
    }
  }
});
```

**Usage:**
```typescript
// ✅ Correct - Fetch jobs with cache
const { data: jobs, isLoading, error } = useQuery({
  queryKey: ['jobs', tenantId],
  queryFn: () => jobService.getJobs(tenantId),
  staleTime: 1000 * 60 * 5,  // 5 min TTL
});

// ✅ Correct - Mutations for creating timecards
const { mutate: createTimecard } = useMutation({
  mutationFn: (data: CreateTimecardDto) => timecardService.create(data),
  onSuccess: () => {
    // Invalidate and refetch
    queryClient.invalidateQueries({ queryKey: ['timecards'] });
  }
});
```

#### WatermelonDB Offline Storage

**Usage Pattern:**
```typescript
// 1. Write to WatermelonDB first (offline support)
await database.write(async () => {
  const timecard = await timecardCollection.create(tc => {
    tc.userId = userId;
    tc.hours = 8;
    tc.jobId = jobId;
    tc.syncedAt = null;  // Mark as not synced
  });
});

// 2. Queue sync operation (background)
await syncQueue.enqueue({
  type: 'CREATE',
  entity: 'timecard',
  entityId: timecard.id,
  timestamp: new Date()
});

// 3. When online, background sync runs
// Sync service batches changes and sends to backend
// Backend acknowledges and client marks as synced
```

**Separation of Concerns:**
- **Zustand:** Auth, UI, tenant info (app-level state)
- **React Query:** Server-sourced data with caching
- **WatermelonDB:** Offline mutations, local sync queue
- **Combination:** Mobile works offline with WatermelonDB, syncs via React Query mutations

---

### **Offline Sync Payload Format**

#### Push Payload (Mobile → Backend)

```json
{
  "changes": {
    "timecards": {
      "created": [
        {
          "id": "tc_123",
          "userId": "u_456",
          "jobId": "j_789",
          "hours": 8,
          "entryDate": "2026-05-08",
          "notes": null,
          "clientTimestamp": "2026-05-08T14:32:00Z"
        }
      ],
      "updated": [
        {
          "id": "tc_456",
          "hours": 7.5,
          "notes": "Left early for appointment",
          "clientTimestamp": "2026-05-08T14:35:00Z"
        }
      ],
      "deleted": ["tc_789"]
    }
  },
  "clientTimestamp": "2026-05-08T14:35:00Z"
}
```

**Rules:**
- Changes grouped by entity type (timecards, corrections, approvals)
- Each change includes `clientTimestamp` for conflict resolution
- Deleted items: just IDs (soft deletes on backend)
- Batch all pending changes in one sync

#### Sync Response (Backend → Mobile)

```json
{
  "ack": {
    "timecards": {
      "created": ["tc_123"],
      "updated": ["tc_456"],
      "deleted": ["tc_789"]
    }
  },
  "serverTimestamp": "2026-05-08T14:35:00Z",
  "conflicts": []
}
```

#### Conflict Handling

```json
{
  "ack": { ... },
  "serverTimestamp": "2026-05-08T14:35:00Z",
  "conflicts": [
    {
      "id": "tc_999",
      "type": "DUPLICATE_ENTRY",
      "serverVersion": {
        "id": "tc_999",
        "hours": 8,
        "serverTimestamp": "2026-05-08T14:30:00Z"
      },
      "clientVersion": {
        "id": "tc_999",
        "hours": 8,
        "clientTimestamp": "2026-05-08T14:32:00Z"
      },
      "resolution": "USE_SERVER",
      "reason": "Server timestamp is newer (server wins)"
    }
  ]
}
```

**Conflict Resolution Rule:** Last-write-wins using server timestamp
- Server timestamp is source of truth
- Newer timestamp always wins
- Client discards local version of conflicted entries
- Mobile notifies user of conflicts (minimal, usually none)

---

### **Component Organization Pattern**

#### By Feature (Recommended)

```
src/
  features/
    authentication/
      components/
        LoginForm.tsx
        RegisterForm.tsx
      hooks/
        useAuth.ts
        useLogin.ts
      services/
        authService.ts
      types/
        auth.types.ts
    
    timecard/
      components/
        TimecardForm.tsx
        TimecardList.tsx
        TimecardDetail.tsx
      hooks/
        useTimecard.ts
        useTimecardSync.ts
      services/
        timecardService.ts
        timecardRepository.ts
      types/
        timecard.types.ts
    
    approval/
      components/
        ApprovalDashboard.tsx
        ApprovalCard.tsx
        FlagTimecard.tsx
      hooks/
        useApprovals.ts
      services/
        approvalService.ts
      types/
        approval.types.ts
    
  shared/
    components/
      Button/
        Button.tsx
        Button.styles.ts
      Modal/
        Modal.tsx
        Modal.styles.ts
      Form/
        Input.tsx
        Select.tsx
    hooks/
      useAuth.ts
      useTenant.ts
      useFetch.ts
    utils/
      formatDate.ts
      formatCurrency.ts
      parseError.ts
    types/
      common.types.ts
      api.types.ts

  App.tsx
  index.tsx
```

**Rules:**
- Each feature is self-contained
- Shared components in `shared/`
- Utilities in `shared/utils/`
- Types: co-located with feature or in `shared/types/`
- Tests: `*.test.ts` co-located with source files

---

### **Enforcement Guidelines**

#### All AI Agents MUST:

✅ **Database Layer:**
- Use lowercase, snake_case table and column names
- Include tenant_id on every table for multi-tenancy
- Include created_at, updated_at, synced_at timestamps
- Use is_deleted for soft deletes (never hard delete)

✅ **API Layer:**
- Use REST endpoints with lowercase, plural resources
- Wrap all responses in {data, meta} format
- Return consistent error format {statusCode, message, error, details}
- Use camelCase for JSON field names
- Implement NestJS exception handling consistently

✅ **Mobile Layer:**
- Use PascalCase for component files and names
- Use camelCase for functions, variables, hooks
- Organize by feature, not by type
- Use Zustand for auth/UI, React Query for server data
- Write to WatermelonDB before API sync

✅ **Data Integrity:**
- Validate input on both mobile and backend
- Log auth events and errors with context
- Never log passwords, tokens, or PII
- Use server timestamp for offline sync conflict resolution

#### Pattern Verification Checklist:

Before submitting code for review:
- [ ] All database tables have tenant_id
- [ ] All API responses use {data, meta} wrapper
- [ ] All errors follow {statusCode, message, error, details} format
- [ ] Component files use PascalCase
- [ ] Functions/variables use camelCase
- [ ] Timestamps are ISO 8601 format
- [ ] Multi-tenancy guards on all protected endpoints
- [ ] No sensitive data in logs

These patterns ensure consistent, conflict-free implementation across all teams and AI agents.

## MVP Critical Patterns: Offline, Session Management & UX Confirmation

These patterns address field-critical scenarios for the MVP and must be implemented consistently across all teams.

---

### **Pattern 8: Mobile Connectivity Detection & Offline Sync**

**The Challenge:** Field foremen work in areas with unreliable connectivity. The app must detect when it's offline and handle sync gracefully when connection returns.

**Decision:** Use React Native NetInfo library for real-time network status detection with automatic background sync.

**Implementation Pattern:**

**1. Network Status Detection Setup**

```typescript
// Mobile: shared/services/connectivity/connectivityService.ts
import NetInfo from '@react-native-netinfo/netinfo';

interface ConnectivityState {
  isOnline: boolean;
  isConnected: boolean;
  type: 'wifi' | 'cellular' | 'none' | 'unknown';
  lastStatusChange: Date;
}

export const useConnectivityMonitor = () => {
  const [connectivity, setConnectivity] = useState<ConnectivityState>({
    isOnline: true,
    isConnected: true,
    type: 'unknown',
    lastStatusChange: new Date()
  });

  useEffect(() => {
    // Subscribe to network state changes
    const unsubscribe = NetInfo.addEventListener(state => {
      const isOnline = state.isConnected && state.isInternetReachable;
      
      if (isOnline !== connectivity.isOnline) {
        setConnectivity({
          isOnline,
          isConnected: state.isConnected ?? false,
          type: state.type ?? 'unknown',
          lastStatusChange: new Date()
        });

        // Trigger sync when connectivity returns
        if (isOnline) {
          syncEngine.triggerSync();
        }
      }
    });

    return unsubscribe;
  }, []);

  return connectivity;
};
```

**2. Sync Trigger Points**

Sync is triggered in these scenarios:

| Trigger | When | Action |
|---|---|---|
| **App Launch** | Every time app opens | Check for pending local changes, sync if online |
| **Connectivity Restored** | Network status changes from offline → online | Immediately trigger background sync |
| **Manual Retry** | User taps "Sync" button | Attempt sync regardless of network status (show error if offline) |
| **Periodic Background** | Every 5 minutes (if online) | Queue any new changes for sync |
| **Before Critical Action** | Before user submits timecards | Quick sync check (show offline indicator if offline) |

**3. UI Indicators**

**App-Level Status Bar (Top of Screen):**
```typescript
<ConnectivityStatusBar />
  
// Shows one of:
✓ "Synced 2 min ago"           // (green checkmark, normal text)
⟳ "Syncing..."                  // (spinner, yellow text)
⚠️ "Sync failed. Tap to retry"  // (warning icon, red text, tappable)
📴 "Offline - will sync when online"  // (offline icon, gray text)
```

**Timecard Entry Screen (During Submission):**
```typescript
<SubmitButton 
  isLoading={isSubmitting}
  isOffline={!connectivity.isOnline}
/>

// Button states:
Normal:     "Submit Timecards"
Submitting: "Submitting..." (spinner, disabled)
Success:    "✓ Submitted" (green, disabled for 2s then reset)
Offline:    "Save Offline" (disabled submit, shows offline message)
```

**Offline Indicator (Persistent):**
```typescript
{!connectivity.isOnline && (
  <View style={styles.offlineBanner}>
    <Icon name="wifi-off" />
    <Text>Offline mode - changes will sync when online</Text>
  </View>
)}
```

**4. Sync Engine Behavior**

```typescript
// Mobile: shared/services/sync/syncEngine.ts
export class SyncEngine {
  async triggerSync() {
    // 1. Check connectivity
    const state = await NetInfo.fetch();
    if (!state.isConnected) {
      logger.info('Offline - sync deferred');
      return; // Sync will retry when connectivity restored
    }

    // 2. Get pending changes from WatermelonDB
    const pendingChanges = await database.write(async () => {
      return await timecardCollection
        .query(Q.where('synced_at', Q.eq(null)))
        .fetch();
    });

    if (pendingChanges.length === 0) {
      logger.info('No pending changes to sync');
      return;
    }

    // 3. Attempt sync
    try {
      await this.pushChangesToBackend(pendingChanges);
      
      // 4. Mark entries as synced
      await database.write(async () => {
        for (const entry of pendingChanges) {
          await entry.update(record => {
            record.synced_at = new Date();
          });
        }
      });

      logger.info(`Synced ${pendingChanges.length} records`);
      
      // 5. Notify UI of success
      Toast.show({
        type: 'success',
        text1: '✓ Submitted to server',
        duration: 2000
      });
    } catch (error) {
      logger.error('Sync failed', { error });
      
      // Leave entries marked as unsynced for retry
      Toast.show({
        type: 'error',
        text1: '⚠️ Sync failed',
        text2: 'Tap status to retry'
      });
    }
  }
}
```

**5. Offline Data Persistence (MVP Strategy)**

- **Local Cache TTL:** Keep all synced timecards locally indefinitely (device storage)
- **Sync Mark:** `synced_at` field indicates whether entry has been synced
- **Retry Strategy:** Failed syncs persist locally and retry on next sync trigger
- **Data Safety:** WatermelonDB transaction guarantees no partial saves (all-or-nothing)

**Consistency Rules:**

✅ **MUST:** App must detect network changes within 5 seconds  
✅ **MUST:** Auto-sync must trigger immediately when connectivity restored  
✅ **MUST:** User must see sync status indicator at all times (online or offline)  
✅ **MUST:** Offline timecards must be marked locally and synced on reconnect  
✅ **MUST:** No data loss if app crashes during sync (WatermelonDB transactions)  
✅ **MUST NOT:** Modify entries while sync is in progress (queue-based approach)  

---

### **Pattern 9: Session Management & Token Refresh**

**The Challenge:** AccessToken expires after 15 minutes. In field scenarios with connectivity gaps, the token might expire while user is offline. The app must refresh transparently without interrupting the user.

**Decision:** Use API interceptor to automatically refresh AccessToken when expired, retrying the original request.

**Implementation Pattern:**

**1. Token Refresh Flow**

```
User action (submit timecards)
    ↓
API request with AccessToken
    ↓
[Online?] → No → Queue for later sync
    ↓ Yes
[Token valid?] → Yes → Success ✓
    ↓ No (401 Unauthorized)
Attempt refresh with RefreshToken
    ↓
[Refresh successful?] → Yes → Retry original request
    ↓ No
Show login screen (RefreshToken expired or invalid)
```

**2. API Client Setup**

```typescript
// Mobile: shared/services/api/client.ts
import axios, { AxiosError, InternalAxiosRequestConfig } from 'axios';
import { useAuthStore } from '../store/authStore';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// Response interceptor: handle 401 and refresh token
apiClient.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const originalRequest = error.config as InternalAxiosRequestConfig & { _retry?: boolean };

    // If 401 (Unauthorized) and haven't already retried
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        // Attempt to refresh token
        const authStore = useAuthStore.getState();
        const newAccessToken = await authStore.refreshAuthToken();

        // Add new token to request
        originalRequest.headers.Authorization = `Bearer ${newAccessToken}`;

        // Retry original request
        return apiClient(originalRequest);
      } catch (refreshError) {
        // Refresh failed - token expired or invalid
        logger.error('Token refresh failed', refreshError);
        
        // Log user out and show login screen
        const authStore = useAuthStore.getState();
        authStore.logout();
        
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);
```

**3. Token Refresh API Endpoint (Backend)**

```typescript
// Backend: src/modules/auth/auth.controller.ts
@Post('refresh')
@Public() // No JWT required for this endpoint
async refreshToken(@Body() dto: RefreshTokenDto) {
  return await this.authService.refreshToken(dto.refreshToken);
}

// Returns:
{
  "data": {
    "accessToken": "new_jwt_token_here",
    "expiresIn": 900  // 15 minutes in seconds
  },
  "meta": {
    "timestamp": "2026-05-08T14:32:00Z"
  }
}
```

**4. Zustand Auth Store**

```typescript
// Mobile: shared/store/authStore.ts
interface AuthStore {
  user: User | null;
  accessToken: string | null;
  refreshToken: string | null;
  refreshAuthToken: () => Promise<string>; // Returns new access token
  logout: () => void;
}

export const useAuthStore = create<AuthStore>((set, get) => ({
  user: null,
  accessToken: null,
  refreshToken: null,

  refreshAuthToken: async () => {
    const { refreshToken } = get();
    
    if (!refreshToken) {
      throw new Error('No refresh token available');
    }

    try {
      // Call refresh endpoint (without Authorization header)
      const response = await axios.post(`${API_BASE_URL}/auth/refresh`, {
        refreshToken
      });

      const newAccessToken = response.data.data.accessToken;

      // Update store with new token
      set({ accessToken: newAccessToken });

      // Update secure storage
      await secureStorage.set('accessToken', newAccessToken);

      return newAccessToken;
    } catch (error) {
      // Refresh failed - clear auth state
      set({ user: null, accessToken: null, refreshToken: null });
      await secureStorage.clear();
      throw error;
    }
  },

  logout: () => {
    set({ user: null, accessToken: null, refreshToken: null });
    // Clear secure storage
  }
}));
```

**5. Offline Token Refresh Handling**

If token expires while app is offline:
- RefreshToken attempt fails (no connectivity)
- Original sync request queued locally
- When connectivity restored: sync engine triggers, token refresh succeeds, queued request retried

**Consistency Rules:**

✅ **MUST:** API interceptor automatically refresh on 401 response  
✅ **MUST:** Only retry once (prevent infinite loops)  
✅ **MUST:** RefreshToken stored securely (react-native-keychain)  
✅ **MUST:** AccessToken in memory only (lost on app exit)  
✅ **MUST:** Expired RefreshToken logs user out and shows login screen  
✅ **MUST NOT:** Expose token details in logs or error messages  
✅ **MUST NOT:** Store either token in AsyncStorage (insecure)  

---

### **Pattern 10: UX Confirmation Patterns**

**The Challenge:** Field workers need certainty that their time entries were saved. Without clear confirmation, they may:
- Submit twice thinking first attempt failed
- Close app unsure if data persisted
- Lose trust in the app

**Decision:** Implement multi-stage confirmation: immediate local save notification, followed by sync status visibility.

**Implementation Pattern:**

**1. Timecard Submission Confirmation Flow**

```
User taps "Submit Timecards"
    ↓
Button shows spinner + "Submitting..."
    ↓
Save to WatermelonDB (local)
    ↓
Show toast: "✓ Saved to device" (2 sec)
    ↓
[Attempt sync if online]
    ↓
Sync succeeds → Toast: "✓ Submitted to server"
           ↓ Sync fails → Toast: "⚠️ Will sync when online"
           ↓ Offline → Toast: "✓ Saved offline"
    ↓
Button returns to normal "Submit Timecards"
```

**2. Toast Notifications (Mobile)**

```typescript
// Mobile: shared/services/notification/notificationService.ts
export enum ToastType {
  SUCCESS = 'success',
  ERROR = 'error',
  WARNING = 'warning',
  INFO = 'info'
}

export const showToast = (
  message: string,
  type: ToastType = ToastType.INFO,
  duration: number = 2000
) => {
  Toast.show({
    type,
    text1: message,
    position: 'top',
    topOffset: 60,
    duration,
    visibilityTime: duration,
  });
};

// Usage in timecard submission:
async function submitTimecards(timecards: Timecard[]) {
  try {
    // 1. Save locally
    await database.write(async () => {
      for (const tc of timecards) {
        await timecardCollection.create(record => {
          Object.assign(record, tc);
          record.synced_at = null; // Mark as pending sync
        });
      }
    });

    showToast(`✓ Saved ${timecards.length} timecard${timecards.length > 1 ? 's' : ''} to device`, 'success');

    // 2. Attempt sync if online
    if (connectivity.isOnline) {
      await syncEngine.triggerSync();
      showToast('✓ Submitted to server', 'success');
    } else {
      showToast('✓ Saved offline - will submit when online', 'info');
    }

  } catch (error) {
    showToast('❌ Failed to save timecards', 'error', 3000);
    logger.error('Timecard submission failed', error);
  }
}
```

**3. Persistent Sync Status Indicator**

**Location:** Top of screen (always visible)

```typescript
// Mobile: shared/components/ConnectivityStatusBar.tsx
export const ConnectivityStatusBar = () => {
  const connectivity = useConnectivityMonitor();
  const { lastSyncTime } = useSyncStatus(); // From sync store

  if (!connectivity.isOnline) {
    return (
      <View style={styles.offlineBar}>
        <Icon name="wifi-off" size={16} color="red" />
        <Text>📴 Offline - changes will sync when online</Text>
      </View>
    );
  }

  if (lastSyncTime) {
    const minutesAgo = getMinutesDiff(lastSyncTime);
    return (
      <View style={styles.syncedBar}>
        <Icon name="check-circle" size={16} color="green" />
        <Text>✓ Synced {minutesAgo} min ago</Text>
      </View>
    );
  }

  return (
    <View style={styles.syncingBar}>
      <ActivityIndicator size="small" color="blue" />
      <Text>⟳ Syncing...</Text>
    </View>
  );
};
```

**4. Submission Button States**

```typescript
// Mobile: features/timecard/components/SubmitButton.tsx
interface SubmitButtonProps {
  onSubmit: () => Promise<void>;
  timecardCount: number;
  isOffline: boolean;
}

export const SubmitButton = ({ onSubmit, timecardCount, isOffline }: SubmitButtonProps) => {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [justSubmitted, setJustSubmitted] = useState(false);

  const handleSubmit = async () => {
    setIsSubmitting(true);
    try {
      await onSubmit();
      setJustSubmitted(true);
      setTimeout(() => setJustSubmitted(false), 2000); // Reset after 2s
    } finally {
      setIsSubmitting(false);
    }
  };

  // Button text based on state
  let buttonText = `Submit ${timecardCount} Timecard${timecardCount !== 1 ? 's' : ''}`;
  if (isSubmitting) buttonText = 'Submitting...';
  if (justSubmitted) buttonText = '✓ Submitted';
  if (isOffline) buttonText = 'Save Offline';

  return (
    <TouchableOpacity
      style={[
        styles.button,
        isSubmitting && styles.buttonDisabled,
        justSubmitted && styles.buttonSuccess,
        isOffline && styles.buttonOffline
      ]}
      onPress={handleSubmit}
      disabled={isSubmitting || (justSubmitted && !isOffline)}
    >
      <Text style={styles.buttonText}>{buttonText}</Text>
    </TouchableOpacity>
  );
};
```

**5. Approval Status Indicators**

When HR approves or flags a timecard:
- Badge count on "Approvals" tab shows number of flagged entries
- In approval list: "Flag" and "Approve" buttons show status
- Timeline: Foreman sees timestamp of when HR acted

```typescript
// Mobile: features/approval/components/ApprovalCard.tsx
<View style={styles.card}>
  <Text>{timecard.worker_name} - {timecard.hours}h</Text>
  
  {timecard.approval_status === 'flagged' && (
    <View style={styles.flaggedBadge}>
      <Text>⚠️ Flagged for review</Text>
      {timecard.approval_note && <Text style={styles.note}>{timecard.approval_note}</Text>}
    </View>
  )}
  
  {timecard.approval_status === 'approved' && (
    <View style={styles.approvedBadge}>
      <Text>✓ Approved by HR</Text>
      <Text style={styles.timestamp}>
        {formatDate(timecard.approved_at)}
      </Text>
    </View>
  )}
</View>
```

**Consistency Rules:**

✅ **MUST:** Show immediate toast after local save  
✅ **MUST:** Show sync status indicator at all times  
✅ **MUST:** Submission button disabled while syncing  
✅ **MUST:** Success confirmation visible for 2+ seconds  
✅ **MUST:** Error messages show "Tap to retry" for sync failures  
✅ **MUST:** Offline indicator always visible when offline  
✅ **MUST NOT:** Show technical error details to field workers  
✅ **MUST NOT:** Allow duplicate submissions (button disabled during sync)  

---

### **MVP Implementation Sequence**

These three patterns should be implemented in this order:

**Phase 1 (Foundation):**
1. ConnectivityService (NetInfo setup) — 4 hours
2. Sync status indicator (visual feedback) — 4 hours
3. Simple toast notifications — 2 hours

**Phase 2 (Authentication):**
4. Token refresh interceptor — 6 hours
5. Offline token handling — 4 hours

**Phase 3 (Complete):**
6. Multi-stage submission confirmation — 4 hours
7. Approval status indicators — 4 hours

**Total estimated effort:** ~28 hours (~3.5 days for team of 2-3 developers)

## Project Structure & Boundaries

### Complete Mobile App Structure (React Native + Expo + Obytes Starter)

```
field-time-app/
├── README.md
├── package.json
├── package-lock.json
├── .env
├── .env.example
├── .gitignore
├── .eslintrc.json
├── .prettierrc.json
├── tsconfig.json
├── eas.json                           # EAS Build config for iOS App Store
├── app.json                           # Expo app config
│
├── .github/
│   └── workflows/
│       └── ci.yml                     # GitHub Actions for tests
│
├── src/
│   ├── index.tsx                      # App entry point
│   │
│   ├── app/
│   │   ├── RootLayout.tsx             # Root navigation layout
│   │   ├── _layout.tsx                # Expo Router layout
│   │   └── (tabs)/
│   │       ├── index.tsx              # Home/dashboard
│   │       ├── _layout.tsx
│   │       └── ...                    # Other tab screens
│   │
│   ├── features/
│   │   ├── auth/
│   │   │   ├── components/
│   │   │   │   ├── LoginForm.tsx
│   │   │   │   ├── LoginForm.test.tsx
│   │   │   │   └── LoginForm.styles.ts
│   │   │   ├── hooks/
│   │   │   │   ├── useAuth.ts
│   │   │   │   ├── useLogin.ts
│   │   │   │   └── useLogin.test.ts
│   │   │   ├── services/
│   │   │   │   └── authService.ts
│   │   │   ├── types/
│   │   │   │   └── auth.types.ts
│   │   │   └── store/
│   │   │       └── authStore.ts       # Zustand auth store
│   │   │
│   │   ├── timecard/
│   │   │   ├── components/
│   │   │   │   ├── TimecardMatrix.tsx     # Main time entry UI
│   │   │   │   ├── TimecardMatrix.test.tsx
│   │   │   │   ├── TimecardForm.tsx
│   │   │   │   ├── TimecardList.tsx
│   │   │   │   └── TimecardCard.tsx
│   │   │   ├── hooks/
│   │   │   │   ├── useTimecard.ts
│   │   │   │   ├── useTimecardForm.ts
│   │   │   │   └── useTimecardSync.ts
│   │   │   ├── services/
│   │   │   │   ├── timecardService.ts
│   │   │   │   ├── timecardRepository.ts   # WatermelonDB queries
│   │   │   │   └── timecardService.test.ts
│   │   │   ├── types/
│   │   │   │   └── timecard.types.ts
│   │   │   └── screens/
│   │   │       ├── TimecardEntryScreen.tsx
│   │   │       └── TimecardHistoryScreen.tsx
│   │   │
│   │   ├── correction/
│   │   │   ├── components/
│   │   │   │   ├── CorrectionForm.tsx
│   │   │   │   ├── CorrectionHistory.tsx
│   │   │   │   └── AuditTrail.tsx
│   │   │   ├── hooks/
│   │   │   │   └── useCorrection.ts
│   │   │   ├── services/
│   │   │   │   └── correctionService.ts
│   │   │   ├── types/
│   │   │   │   └── correction.types.ts
│   │   │   └── screens/
│   │   │       └── CorrectionScreen.tsx
│   │   │
│   │   ├── admin/
│   │   │   ├── components/
│   │   │   │   ├── JobForm.tsx
│   │   │   │   ├── CrewManagement.tsx
│   │   │   │   ├── PhaseForm.tsx
│   │   │   │   └── WorkerList.tsx
│   │   │   ├── hooks/
│   │   │   │   ├── useJobs.ts
│   │   │   │   ├── useCrews.ts
│   │   │   │   └── usePhases.ts
│   │   │   ├── services/
│   │   │   │   ├── jobService.ts
│   │   │   │   ├── crewService.ts
│   │   │   │   └── phaseService.ts
│   │   │   ├── types/
│   │   │   │   ├── job.types.ts
│   │   │   │   ├── crew.types.ts
│   │   │   │   └── phase.types.ts
│   │   │   └── screens/
│   │   │       ├── AdminDashboardScreen.tsx
│   │   │       ├── JobSetupScreen.tsx
│   │   │       └── CrewManagementScreen.tsx
│   │   │
│   │   └── approval/
│   │       ├── components/
│   │       │   ├── ApprovalDashboard.tsx
│   │       │   ├── TimecardCard.tsx
│   │       │   ├── FlagDialog.tsx
│   │       │   └── ApprovalHistory.tsx
│   │       ├── hooks/
│   │       │   └── useApprovals.ts
│   │       ├── services/
│   │       │   └── approvalService.ts
│   │       ├── types/
│   │       │   └── approval.types.ts
│   │       └── screens/
│   │           ├── ApprovalDashboardScreen.tsx
│   │           └── TimecardReviewScreen.tsx
│   │
│   ├── shared/
│   │   ├── components/
│   │   │   ├── Button/ (Button.tsx, Button.styles.ts, Button.test.tsx)
│   │   │   ├── Modal/ (Modal.tsx, Modal.styles.ts)
│   │   │   ├── Input/ (TextInput.tsx, NumberInput.tsx)
│   │   │   ├── Select/ (Picker.tsx)
│   │   │   ├── Form/ (FormField.tsx, FormError.tsx)
│   │   │   └── Loading/ (LoadingIndicator.tsx)
│   │   │
│   │   ├── hooks/
│   │   │   ├── useAuth.ts            # Global auth hook
│   │   │   ├── useTenant.ts          # Tenant context hook
│   │   │   ├── useFetch.ts           # Custom fetch with error handling
│   │   │   ├── useOfflineSync.ts     # Offline sync coordination
│   │   │   └── useLocalStorage.ts
│   │   │
│   │   ├── services/
│   │   │   ├── api/
│   │   │   │   ├── client.ts         # REST API client setup
│   │   │   │   ├── interceptors.ts   # Request/response interceptors
│   │   │   │   └── errorHandler.ts
│   │   │   ├── storage/
│   │   │   │   ├── secureStorage.ts  # react-native-keychain wrapper
│   │   │   │   └── localStorage.ts
│   │   │   ├── sync/
│   │   │   │   ├── syncEngine.ts     # WatermelonDB sync coordinator
│   │   │   │   ├── syncQueue.ts      # Offline sync queue management
│   │   │   │   └── conflictResolver.ts
│   │   │   └── notification/
│   │   │       └── notificationService.ts
│   │   │
│   │   ├── context/
│   │   │   ├── AuthContext.tsx
│   │   │   ├── TenantContext.tsx
│   │   │   └── UIContext.tsx
│   │   │
│   │   ├── store/
│   │   │   ├── authStore.ts          # Zustand auth store
│   │   │   ├── uiStore.ts            # UI state (theme, loading)
│   │   │   └── tenantStore.ts        # Current tenant
│   │   │
│   │   ├── utils/
│   │   │   ├── formatDate.ts
│   │   │   ├── formatTime.ts
│   │   │   ├── parseError.ts         # API error parser
│   │   │   ├── validation.ts
│   │   │   ├── logger.ts
│   │   │   └── constants.ts
│   │   │
│   │   └── types/
│   │       ├── api.types.ts          # API response/request types
│   │       ├── common.types.ts
│   │       ├── user.types.ts
│   │       └── sync.types.ts
│   │
│   └── database/
│       ├── index.ts                  # WatermelonDB setup
│       ├── schema.ts                 # Database schema
│       ├── collections/
│       │   ├── users.ts
│       │   ├── timecards.ts
│       │   ├── jobs.ts
│       │   ├── phases.ts
│       │   ├── corrections.ts
│       │   └── approvals.ts
│       └── migrations/
│           └── migrations.ts
│
├── tests/
│   ├── __mocks__/
│   │   ├── authService.mock.ts
│   │   └── api.mock.ts
│   ├── integration/
│   │   ├── offline-sync.integration.test.ts
│   │   └── auth.integration.test.ts
│   └── e2e/
│       ├── timecard-entry.e2e.test.ts
│       ├── offline-workflow.e2e.test.ts
│       └── approval.e2e.test.ts
│
└── .detox/                           # Detox E2E testing config
    └── config.json
```

---

### **Complete Backend API Structure** (NestJS + PostgreSQL)

```
field-time-api/
├── README.md
├── package.json
├── package-lock.json
├── .env
├── .env.example
├── .env.test
├── .gitignore
├── .eslintrc.json
├── .prettierrc.json
├── tsconfig.json
├── tsconfig.build.json
├── nest-cli.json
├── jest.config.js
├── docker-compose.yml               # Local PostgreSQL
├── Dockerfile
├── .dockerignore
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml                # GitHub Actions: test, build, deploy
│
├── src/
│   ├── main.ts                      # NestJS app bootstrap
│   ├── app.module.ts                # Root application module
│   │
│   ├── config/
│   │   ├── database.config.ts       # TypeORM configuration
│   │   ├── jwt.config.ts            # JWT strategy config
│   │   ├── app.config.ts            # App-level config
│   │   └── logger.config.ts         # Winston logger setup
│   │
│   ├── common/
│   │   ├── decorators/
│   │   │   ├── tenant.decorator.ts
│   │   │   ├── user.decorator.ts
│   │   │   └── public.decorator.ts
│   │   ├── filters/
│   │   │   └── exception.filter.ts  # Global error handling
│   │   ├── guards/
│   │   │   ├── jwt.guard.ts
│   │   │   ├── tenant.guard.ts      # Multi-tenancy schema switching
│   │   │   └── role.guard.ts
│   │   ├── interceptors/
│   │   │   ├── logging.interceptor.ts
│   │   │   ├── transform.interceptor.ts
│   │   │   └── tenant.interceptor.ts
│   │   └── pipes/
│   │       └── validation.pipe.ts
│   │
│   ├── modules/
│   │   ├── auth/
│   │   │   ├── auth.module.ts
│   │   │   ├── auth.controller.ts
│   │   │   ├── auth.service.ts
│   │   │   ├── jwt.strategy.ts
│   │   │   ├── jwt-refresh.strategy.ts
│   │   │   ├── dtos/ (login.dto.ts, refresh.dto.ts, auth-response.dto.ts)
│   │   │   ├── entities/ (token.entity.ts)
│   │   │   └── auth.service.spec.ts
│   │   │
│   │   ├── users/
│   │   │   ├── users.module.ts
│   │   │   ├── users.controller.ts
│   │   │   ├── users.service.ts
│   │   │   ├── users.repository.ts
│   │   │   ├── dtos/ (create-user.dto.ts, update-user.dto.ts, user.dto.ts)
│   │   │   ├── entities/ (user.entity.ts)
│   │   │   └── users.service.spec.ts
│   │   │
│   │   ├── timecards/
│   │   │   ├── timecards.module.ts
│   │   │   ├── timecards.controller.ts
│   │   │   ├── timecards.service.ts
│   │   │   ├── timecards.repository.ts
│   │   │   ├── dtos/ (create-timecard.dto.ts, update-timecard.dto.ts)
│   │   │   ├── entities/ (timecard.entity.ts)
│   │   │   └── timecards.service.spec.ts
│   │   │
│   │   ├── corrections/
│   │   │   ├── corrections.module.ts
│   │   │   ├── corrections.service.ts
│   │   │   ├── entities/ (correction.entity.ts)
│   │   │   └── corrections.service.spec.ts
│   │   │
│   │   ├── jobs/
│   │   │   ├── jobs.module.ts
│   │   │   ├── jobs.controller.ts
│   │   │   ├── jobs.service.ts
│   │   │   ├── jobs.repository.ts
│   │   │   ├── dtos/ (create-job.dto.ts, job.dto.ts)
│   │   │   ├── entities/ (job.entity.ts)
│   │   │   └── jobs.service.spec.ts
│   │   │
│   │   ├── work-phases/
│   │   │   ├── phases.module.ts
│   │   │   ├── phases.controller.ts
│   │   │   ├── phases.service.ts
│   │   │   ├── dtos/ (phase.dto.ts)
│   │   │   ├── entities/ (phase.entity.ts)
│   │   │   └── phases.service.spec.ts
│   │   │
│   │   ├── crews/
│   │   │   ├── crews.module.ts
│   │   │   ├── crews.controller.ts
│   │   │   ├── crews.service.ts
│   │   │   ├── dtos/ (create-worker.dto.ts, crew.dto.ts)
│   │   │   ├── entities/ (crew.entity.ts)
│   │   │   └── crews.service.spec.ts
│   │   │
│   │   ├── approvals/
│   │   │   ├── approvals.module.ts
│   │   │   ├── approvals.controller.ts
│   │   │   ├── approvals.service.ts
│   │   │   ├── dtos/ (flag-timecard.dto.ts, approval.dto.ts)
│   │   │   ├── entities/ (approval.entity.ts)
│   │   │   └── approvals.service.spec.ts
│   │   │
│   │   ├── sync/
│   │   │   ├── sync.module.ts
│   │   │   ├── sync.controller.ts       # POST /sync/push, GET /sync/pull
│   │   │   ├── sync.service.ts
│   │   │   ├── conflict-resolver.ts
│   │   │   ├── dtos/ (sync-push.dto.ts, sync-pull.dto.ts, sync-response.dto.ts)
│   │   │   └── sync.service.spec.ts
│   │   │
│   │   └── tenants/
│   │       ├── tenants.module.ts
│   │       ├── tenants.service.ts
│   │       ├── tenant-context.ts
│   │       ├── entities/ (tenant.entity.ts)
│   │       └── tenants.service.spec.ts
│   │
│   └── database/
│       ├── migrations/
│       │   ├── 1_init_base_schema.sql
│       │   ├── 2_init_tenant_schema.sql
│       │   ├── 3_add_timestamps.sql
│       │   └── ...
│       └── seeds/
│           └── seed.ts
│
├── test/
│   ├── unit/ (auth.service.spec.ts, timecards.service.spec.ts, sync.service.spec.ts)
│   ├── integration/ (auth.integration.spec.ts, timecard-sync.integration.spec.ts, multi-tenancy.integration.spec.ts)
│   └── e2e/ (auth.e2e.spec.ts, timecard-workflow.e2e.spec.ts, approval-workflow.e2e.spec.ts, offline-sync.e2e.spec.ts)
│
└── docs/
    ├── API.md
    ├── ARCHITECTURE.md
    ├── CONTRIBUTING.md
    └── DEPLOYMENT.md
```

---

### **Architectural Boundaries**

#### **API Boundaries (REST Endpoints)**

**Authentication Endpoints:**
```
POST   /auth/login              # Issue access + refresh tokens
POST   /auth/refresh            # Refresh expired token
POST   /auth/logout             # Invalidate tokens
```

**Timecard Endpoints (Foreman):**
```
GET    /timecards               # List timecards
POST   /timecards               # Create timecard
GET    /timecards/:id           # Get timecard detail
PUT    /timecards/:id           # Update/correct timecard
DELETE /timecards/:id           # Soft delete timecard
```

**Approval Endpoints (HR Admin):**
```
GET    /approvals               # List pending approvals
PUT    /approvals/:id/approve   # Approve timecard
POST   /approvals/:id/flag      # Flag for review
GET    /approvals/:id/history   # Audit trail
```

**Admin Endpoints (Site Admin):**
```
GET    /jobs                    # List jobs
POST   /jobs                    # Create job
GET    /jobs/:jobId/phases      # List work phases
POST   /jobs/:jobId/phases      # Create work phase
GET    /crews                   # List crew rosters
POST   /crews/import            # Import workers (CSV)
```

**Sync Endpoints (Mobile - Offline):**
```
POST   /sync/push               # Push offline changes
GET    /sync/pull               # Pull latest state + conflicts
```

**All Protected Endpoints Enforce:**
- ✅ JWT token validation
- ✅ Multi-tenancy schema isolation
- ✅ Role-based access control

#### **Mobile-Backend Communication**

- **Format:** REST API (JSON request/response)
- **Request Headers:** `Authorization: Bearer {accessToken}`, `Content-Type: application/json`
- **Response Wrapper:** `{data, meta}` for all success responses
- **Error Format:** `{statusCode, message, error, details}` for all errors
- **Offline Sync:** WatermelonDB queues mutations locally, syncs via `/sync/push` endpoint

#### **Component Communication Boundaries**

**Mobile Internal:**
- Zustand stores (auth, UI) for cross-feature state
- React Query for server data caching (5min TTL)
- WatermelonDB for offline mutations
- Feature-specific services for business logic

**Backend Internal:**
- NestJS modules communicate via injected services
- Database transactions for atomic multi-record operations
- Schema switching via TenantGuard (enforced before every controller action)
- No shared in-memory state (stateless API)

#### **Data Boundaries**

**Database:**
- Public schema: tenants table only
- Tenant schemas: isolated data per customer (users, timecards, jobs, etc.)
- No cross-tenant queries possible (schema enforcement)
- Migrations: applied to all schemas via TypeORM

**Offline Cache:**
- WatermelonDB local database (SQLite on device)
- Mirrors server state for offline reading
- Sync queue: durable record of pending mutations
- Conflict resolution: server timestamp authoritative

---

### **Requirements to Structure Mapping**

| Requirement Group | Functional Requirements | Mobile Location | Backend Location | Database |
|---|---|---|---|---|
| Authentication | FR1-7: Login, logout, sessions | `features/auth/` | `modules/auth/` | `users`, auth state |
| Time Entry | FR8-14: Clock in/out, matrix UI | `features/timecard/` | `modules/timecards/` | `timecards` table |
| Corrections | FR15-20: Edit, audit trail, notes | `features/correction/` | `modules/corrections/` | `corrections` table |
| Admin Setup | FR21-27: Jobs, phases, crew mgmt | `features/admin/` | `modules/jobs/`, `modules/crews/` | `jobs`, `work_phases`, `workers` |
| Offline Sync | FR28-33: Local cache, sync-on-reconnect | `database/`, `services/sync/` | `modules/sync/` | WatermelonDB (local) |
| Multi-Tenancy | FR34-36: Schema isolation, guards | `shared/context/` | `modules/tenants/`, Guards | Schema per tenant |
| Approvals | FR37-45: Dashboard, flagging, workflow | `features/approval/` | `modules/approvals/` | `approvals` table |

---

### **Cross-Cutting Concern Integration**

**Authentication & Authorization:**
- Mobile: Zustand authStore holds tokens, useAuth hook for components
- Backend: JwtStrategy validates token, TenantGuard switches schema, RoleGuard checks permissions
- Data: JWT contains user_id, tenant_id, roles; used to filter all queries

**Multi-Tenancy:**
- Mobile: TenantContext provides currentTenant to all features
- Backend: TenantGuard on every protected endpoint; queries filtered by tenant_id
- Data: Every table includes tenant_id; foreign keys never cross tenants

**Offline-First Sync:**
- Mobile: WatermelonDB stores mutations, syncEngine coordinates push/pull
- Backend: /sync/push accepts batched changes, resolves conflicts, acknowledges
- Data: clientTimestamp vs serverTimestamp; last-write-wins conflict resolution

**Error Handling & Logging:**
- Mobile: global error boundary, parseError utility for API responses
- Backend: global exception filter, Winston logger for all operations
- Consistency: both use same error format and logging structure

This project structure ensures all teams and AI agents work with aligned file organization, clear boundaries, and explicit requirements mapping.

## Architecture Validation Results

### ✅ Coherence Validation

**Decision Compatibility:** All technology choices work together seamlessly
- ✅ React Native 0.84+ (New Architecture) + Obytes Starter proven production stack
- ✅ NestJS 11+ + TypeORM + PostgreSQL = standard enterprise backend
- ✅ WatermelonDB + last-write-wins + REST API = coherent offline-first pattern
- ✅ JWT + refresh tokens + react-native-keychain = secure mobile authentication
- ✅ Schema-based multi-tenancy + TypeORM + PostgreSQL = database-level isolation
- ✅ Plain JSON logs (MVP) → CloudWatch (Phase 2) = scalable logging evolution
- ✅ All technology versions mutually compatible (no conflicts)

**Pattern Consistency:** Implementation patterns fully support architectural decisions
- ✅ Naming conventions (snake_case DB, camelCase API) consistent across all areas
- ✅ API response format {data, meta} aligns with REST and mobile expectations
- ✅ State management separation (Zustand/React Query/WatermelonDB) enables offline-first
- ✅ Error handling format {statusCode, message, error, details} consistent across layers
- ✅ Multi-tenancy enforcement at API level, schema level, and mobile level = defense in depth

**Structure Alignment:** Project structure enables all architectural decisions
- ✅ Mobile by-feature structure maps directly to PRD requirements
- ✅ Backend by-module structure maps to functional domains
- ✅ Sync endpoints architecture enables offline-first workflow
- ✅ Guard pattern (tenant, JWT, role) enforced at API request boundary
- ✅ Database schema organization supports complete tenant isolation

**Overall Coherence:** ✅ **All decisions work together without conflicts**

---

### ✅ Requirements Coverage Validation

**Functional Requirements:** All 45 FRs architecturally supported

| FR Category | Count | Architecture Support | Status |
|---|---|---|---|
| FR1-7: Authentication | 7 | JWT strategy, mobile store, backend guards | ✅ |
| FR8-14: Time Entry | 7 | Timecard module, REST endpoints, validation | ✅ |
| FR15-20: Corrections | 6 | Corrections service, audit trail, history | ✅ |
| FR21-27: Admin Setup | 7 | Jobs, phases, crews modules, REST CRUD | ✅ |
| FR28-33: Offline Sync | 6 | WatermelonDB, sync endpoints, conflict resolution | ✅ |
| FR34-36: Multi-Tenancy | 3 | Schema isolation, guards, query filtering | ✅ |
| FR37-45: Approvals | 9 | Approvals module, dashboard, workflow | ✅ |
| **TOTAL** | **45** | **100% covered** | **✅** |

**Non-Functional Requirements:** All 26 NFRs architecturally supported

| NFR Category | Count | Architecture Support | Status |
|---|---|---|---|
| Performance (NFR1-6) | 6 | REST API, caching (React Query), optimization | ✅ |
| Security (NFR7-15) | 9 | JWT, TLS, encryption, guards, validation | ✅ |
| Data Integrity (NFR16-20) | 5 | ACID transactions, sync resolution, backups | ✅ |
| Privacy & Compliance (NFR21-26) | 6 | Structured logging, encryption, GDPR patterns | ✅ |
| **TOTAL** | **26** | **100% covered** | **✅** |

**Overall Requirements Coverage:** ✅ **All 71 requirements fully supported**

---

### ✅ Implementation Readiness Validation

**Decision Completeness:**
- ✅ 7 critical architectural decisions documented with technology versions
- ✅ Complete technology stack specified (all libraries, versions, compatibility)
- ✅ 60+ implementation patterns defined across 7 categories
- ✅ Consistency rules comprehensive with concrete examples
- ✅ Enforcement checklist provided for all implementation teams

**Structure Completeness:**
- ✅ Mobile project: 15+ major directories, 50+ key files with purposes
- ✅ Backend project: 12+ NestJS modules, 30+ key files with responsibilities
- ✅ Component boundaries clearly defined and documented
- ✅ Integration points explicitly mapped (API, sync, multi-tenancy)
- ✅ All architectural concerns addressed (auth, data, offline, tenancy)

**Pattern Completeness:**
- ✅ Naming patterns comprehensive (database, API, code, components)
- ✅ API response format: Success and error structures fully specified
- ✅ JSON field naming: Database → API transformation documented
- ✅ Error handling: Exception types mapped to HTTP status codes
- ✅ State management: Clear separation of Zustand, React Query, WatermelonDB
- ✅ Offline sync: Push/pull payload formats and conflict resolution
- ✅ Component organization: By-feature structure with clear folder hierarchy

**Overall Readiness:** ✅ **AI agents have complete, unambiguous architectural guidance**

---

### 📋 Gap Analysis Results

**Critical Gaps:** ❌ **NONE IDENTIFIED**
- All essential architectural decisions made and documented
- All requirements have clear architectural support
- No blocking issues that prevent implementation

**Important Gaps (Post-MVP Fine-Tuning):** 2 items

1. **Database Schema Implementation**
   - Status: Not blocking (designed during implementation)
   - Action: First implementation story: "Initialize project + create database schema from architecture"
   - Timeline: MVP Phase 1

2. **Deployment Configuration**
   - Status: Not blocking (can use local/managed deployment for MVP)
   - Action: Add in Phase 2 after MVP validation
   - Timeline: Phase 2+

**Nice-to-Have Enhancements (Phase 2+):** 3 items

1. **API Documentation** — Swagger/OpenAPI generation template
2. **Performance Testing** — Load testing and benchmark suite
3. **Advanced Monitoring** — CloudWatch/Datadog APM integration

---

### ✅ Architecture Completeness Checklist

**Requirements Analysis:**
- [x] Project context thoroughly analyzed (mobile SaaS, field workers, multi-tenant)
- [x] Scale and complexity assessed (medium-high, full-stack, 7 functional domains)
- [x] Technical constraints identified (iOS-first, offline-lite, schema isolation)
- [x] Cross-cutting concerns mapped (auth, multi-tenancy, offline sync, auditing)

**Architectural Decisions:**
- [x] Critical decisions documented with versions (7 decisions, all verified)
- [x] Technology stack fully specified (React Native + NestJS + PostgreSQL + libraries)
- [x] Integration patterns defined (REST API, WatermelonDB sync, multi-tenancy guards)
- [x] Performance considerations addressed (caching, optimization, response times)

**Implementation Patterns:**
- [x] Naming conventions established (database, API, code, components)
- [x] Structure patterns defined (by-feature mobile, by-module backend)
- [x] Communication patterns specified (REST, response format, error handling)
- [x] Process patterns documented (validation, error handling, loading states)

**Project Structure:**
- [x] Complete directory structure defined (mobile + backend, all files specified)
- [x] Component boundaries established (features, services, shared components)
- [x] Integration points mapped (API endpoints, sync flows, guards)
- [x] Requirements to structure mapping complete (all 71 requirements mapped)

**Checklist Status: 16/16 ✅ COMPLETE**

---

### 🎯 Architecture Readiness Assessment

**Overall Status:** 🟢 **READY FOR IMPLEMENTATION**

**Confidence Level:** 🟢 **HIGH**
- All critical decisions made and fully documented
- Complete requirements coverage verified
- Comprehensive patterns prevent implementation conflicts
- Clear project structure guides all development teams
- No blocking gaps identified

**Key Strengths of This Architecture:**

1. **Complete Technology Stack** — Every layer (mobile, backend, database, sync) fully specified with versions
2. **Production-Proven Decisions** — All choices validated in real-world production systems and research
3. **Comprehensive Consistency Rules** — 60+ patterns ensure AI agents work without conflicts
4. **Clear Component Boundaries** — API, data, and component boundaries explicitly documented
5. **Full Requirements Traceability** — Every requirement mapped to specific architectural components
6. **Security-First Design** — Multi-tenancy, encryption, and validation at every layer
7. **Offline-First Architecture** — Complete sync specification for field operations without connectivity

**Areas for Future Enhancement (Phase 2+):**

1. **API Documentation** — Automated Swagger/OpenAPI generation
2. **Distributed Caching** — Redis for backend scaling beyond single instance
3. **Advanced Monitoring** — CloudWatch/Datadog APM for production observability
4. **Load Testing** — Comprehensive performance testing framework
5. **Deployment Automation** — Infrastructure-as-code (Terraform) for reproducible deploys
6. **Connection Pooling** — Database connection pool optimization for scaling

---

### 📊 Implementation Handoff

**Architecture Document Status:** ✅ **COMPLETE, VALIDATED, READY FOR IMPLEMENTATION**

**Document Contents:**
1. ✅ Project Context Analysis (scope, complexity, constraints)
2. ✅ Core Architectural Decisions (7 critical decisions with rationale)
3. ✅ Starter Template Selection (Obytes + NestJS with versions)
4. ✅ Implementation Patterns (60+ patterns across 7 categories)
5. ✅ Project Structure & Boundaries (complete mobile + backend structure)
6. ✅ Architecture Validation Results (comprehensive validation checklist)

**Implementation Phase Sequence:**

**Phase 1 (MVP Foundation):**
1. Initialize mobile app: `npx create-expo-app field-time-app --template obytes`
2. Initialize backend: `npx @nestjs/cli@latest new field-time-api`
3. Create PostgreSQL schemas (public + tenant schema template)
4. Implement Auth module (login, refresh, JWT strategy)
5. Implement Timecards module (CRUD, multi-tenancy, validation)
6. Implement Sync endpoints (push/pull, conflict resolution)
7. Setup WatermelonDB collections and sync engine
8. Integrate mobile ↔ backend API with offline support

**Phase 1.5 (MVP Testing):**
- Unit tests (Jest for both mobile and backend)
- Integration tests (multi-tenancy isolation verification)
- E2E tests (Detox for mobile, Supertest for backend)
- Sync testing (offline scenarios, conflict resolution)

**Phase 2+ (Growth & Scale):**
- Redis caching layer
- Advanced monitoring (CloudWatch/Datadog)
- Additional features (equipment tracking, cost reporting)
- Payroll integrations
- Android support
- Enhanced offline workflows

**Critical Success Factors:**

✅ Follow all architectural decisions exactly (no deviations)  
✅ Use implementation patterns consistently (naming, structure, communication)  
✅ Respect component boundaries (don't cross architectural lines)  
✅ Validate code against enforcement checklist  
✅ Refer to this document for all architectural questions  

---

**This architecture is now complete and ready to guide implementation teams and AI agents through consistent, coherent development of the field-time-and-attendance platform.**
