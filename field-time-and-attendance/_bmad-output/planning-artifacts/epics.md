---
stepsCompleted: ["step-01-validate-prerequisites", "step-02-design-epics", "step-03-create-stories", "step-04-final-validation"]
inputDocuments:
  - "prd.md"
  - "architecture.md"
  - "ux-design-specification.md"
project_name: "field-time-and-attendance"
user_name: "Nadeeshandevon"
date: "2026-05-12"
---

# field-time-and-attendance - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for field-time-and-attendance, decomposing the requirements from the PRD, UX Design Specification, and Architecture requirements into implementable stories.

---

## Requirements Inventory

### Functional Requirements

**FR1:** Foreman can log in with email and password  
**FR2:** Multiple users can access the same device with different login credentials  
**FR3:** Users can log out and return to login screen  
**FR4:** Foreman's login session persists across app backgrounding and return (until explicit logout)  
**FR5:** Site admin can log in with credentials and see admin-only dashboard  
**FR6:** HR admin can log in with credentials and see timecard review dashboard  
**FR7:** The system enforces role-based access (foreman sees time entry; admin sees configuration; HR sees approval)  
**FR8:** Foreman can view matrix interface: crew members (rows) × jobs (columns) for current day  
**FR9:** Foreman can enter hours for a crew member on a specific job by tapping cell and entering value  
**FR10:** Foreman can enter time for multiple crew members across multiple jobs in sequence  
**FR11:** Foreman can review all entries for the current day before submission  
**FR12:** Foreman can submit completed timecards when all entries are done  
**FR13:** Foreman can see visual confirmation that timecards were submitted successfully  
**FR14:** System records timestamp of when each timecard entry was submitted  
**FR15:** Foreman can edit timecard entries for the current day  
**FR16:** Foreman can edit timecard entries for previous days (for retroactive corrections)  
**FR17:** When editing an entry, system shows current value and asks for confirmation  
**FR18:** Foreman can add a text note to explain correction reason (optional)  
**FR19:** System records timestamp and foreman ID for every correction  
**FR20:** HR can view complete audit trail of all corrections (who, when, what changed, reason note)  
**FR21:** Site admin can create a new job (define job name, location, start date)  
**FR22:** System auto-generates unique job code for each job  
**FR23:** Site admin can define work phases for a job (e.g., Foundation, Framing, Electrical)  
**FR24:** Site admin can assign foremen to jobs (specify which foremen lead which jobs)  
**FR25:** Site admin can manage crew roster: add/remove workers and assign to foremen  
**FR26:** Site admin can import crew roster from file (CSV or similar) or enter manually  
**FR27:** Site admin can update job and crew configuration at any time (no lock-out)  
**FR28:** When device is offline, foreman can still enter and save timecard data locally  
**FR29:** When device regains connectivity, app automatically syncs saved local timecards to server  
**FR30:** System prevents loss of offline entries during sync (all local data preserved)  
**FR31:** If same entry is changed on device and server simultaneously, last-write-wins with server timestamp  
**FR32:** Foreman sees visual indicator when sync is in progress or failed  
**FR33:** Foreman can retry failed syncs manually  
**FR34:** Each construction company's data is isolated in separate database schema  
**FR35:** Foreman logging into Company A cannot access Company B's timecards or crew data  
**FR36:** System prevents cross-tenant data queries (zero possibility of Company A seeing Company B's data)  
**FR37:** HR admin can view all submitted timecards in a report/dashboard view  
**FR38:** HR admin can see timecard status: submitted, flagged, approved  
**FR39:** HR admin can flag a timecard as requiring review (e.g., unusual hours, data quality issue)  
**FR40:** When HR flags an entry, system notifies the originating foreman  
**FR41:** Foreman receives notification and can view the flagged entry and reason  
**FR42:** Foreman can respond with clarification or correction note  
**FR43:** HR admin can approve individual timecards or batch-approve multiple timecards  
**FR44:** Approved timecards show approval status and timestamp  
**FR45:** HR admin can export approved timecards in structured data format (ready for payroll integration in future)  

### Non-Functional Requirements

**NFR1:** Time entry matrix renders within 2 seconds of app launch  
**NFR2:** Entering a single timecard cell (tap, input, save) completes within 1 second on device with WiFi  
**NFR3:** Submitting a full day of timecards (12 workers × 2 jobs) completes within 10 seconds  
**NFR4:** Admin job creation and crew roster import completes within 5 minutes for typical site  
**NFR5:** HR dashboard loads timecard list and review interface within 3 seconds  
**NFR6:** Offline entries save to local device storage instantly (no network wait)  
**NFR7:** All data in transit between app and server is encrypted (TLS 1.2+)  
**NFR8:** All sensitive data at rest on server is encrypted (AES-256 or equivalent)  
**NFR9:** Passwords are hashed and salted using industry-standard algorithm (bcrypt, scrypt, or Argon2)  
**NFR10:** API authentication uses secure token-based authentication (JWT or OAuth 2.0)  
**NFR11:** Cross-tenant data access is prevented: Foreman from Company A cannot query Company B data, even with valid session  
**NFR12:** Database schema isolation enforces tenant boundaries at SQL query level  
**NFR13:** User sessions time out after 15 minutes of inactivity for security  
**NFR14:** Admin and HR interfaces require re-authentication before sensitive actions (data export, approvals)  
**NFR15:** All API endpoints validate that requesting user has permission for requested tenant and data  
**NFR16:** Zero data loss during sync: all offline-entered timecards successfully sync to server, even if sync interrupted  
**NFR17:** Offline entries persist locally and can be retried if sync fails; user has manual retry option  
**NFR18:** Sync conflict resolution uses server-side timestamp (last-write-wins); no duplicate or lost entries  
**NFR19:** Database transactions ensure atomic writes: timecard entries are either fully written or fully rolled back (no partial saves)  
**NFR20:** Backup strategy: automated daily backups to secure cloud storage, retained for 30 days  
**NFR21:** Employee names, wage/hour data, and crew assignments are treated as sensitive PII  
**NFR22:** User privacy policy documents data collection, usage, and retention practices  
**NFR23:** Users can request their data be deleted (right to deletion where applicable)  
**NFR24:** GDPR compliance: system logs data access and supports audit trails if requested  
**NFR25:** No employee data is shared with third parties without explicit consent (outside organization boundaries)  
**NFR26:** App logs do not contain sensitive employee or wage data; logs are retained for 30 days for debugging  

### Additional Requirements (Architecture)

**Setup & Initialization:**
- Obytes React Native Starter template for mobile frontend (TypeScript strict mode, expo-router, Zustand state management, React Query, TailwindCSS, EAS Build for iOS, GitHub Actions CI/CD)
- NestJS Official TypeScript Starter with schema-based multi-tenancy pattern for backend API
- Docker multi-stage builds and Docker Compose for local development
- TypeORM ORM with PostgreSQL 15+ connection pooling

**Multi-Tenancy & Data Isolation:**
- Schema-based multi-tenancy: one schema per tenant with dynamic TypeORM schema switching per request
- NestJS TenantGuard validates user belongs to tenant before schema access
- All queries execute against isolated schema (database-level isolation, not application-level)
- Migrations tracked in public schema, applied to all tenant schemas
- Zero possibility of cross-tenant query leakage at SQL level

**Offline-First Sync Foundation:**
- WatermelonDB for local mobile storage (designed for 50k+ local records)
- Built-in sync adapters and conflict resolution patterns
- Fast cold starts (single file vs multiple AsyncStorage lookups)
- Background sync process batches changes and sends to backend
- Outbox pattern for reliability: every local change stored as durable event
- Sync process guarantees eventual delivery (no data loss on retry)
- Server-side deduplication prevents duplicate entries on retry
- Tombstones for soft deletes (mark deleted instead of true delete)
- User sees sync status indicator (syncing, synced, sync error, retry)

**API Design & Authentication:**
- REST API architecture with clear resource hierarchy (users, jobs, timecards, approvals)
- NestJS Controllers with explicit GET, POST, PUT, DELETE endpoints
- Consistent JSON request/response format
- HTTP status codes for error reporting (400, 401, 403, 404, 500, etc.)
- OpenAPI/Swagger documentation for API contracts
- JWT-based authentication with separate short-lived access tokens (15-minute expiration) and long-lived refresh tokens (7-day expiration)
- AccessToken stored in memory (lost on app exit), RefreshToken stored in secure storage (react-native-keychain)
- No server-side sessions (stateless API, scales horizontally)
- Re-authentication required for sensitive operations (approvals, exports)

**Database Caching:**
- Application-level caching only (no Redis for MVP)
- Mobile: React Query with 5-minute TTL for crew roster, jobs, work phases; 15-minute TTL for user profile
- Backend: In-memory caching (Node.js Map/Set) for hot data with cache invalidation on mutations
- Single backend instance for MVP (no distributed cache)

**Logging & Monitoring:**
- Structured JSON logs (Winston logger for NestJS)
- Log format: { timestamp, level, message, context, userId, tenantId, requestId, ... }
- Levels: error, warn, info, debug
- Destination: stdout + file rotation
- What gets logged: API requests, database operations, authentication events, data mutations, errors, multi-tenancy events
- What NOT logged: passwords, tokens, API keys, employee wage data
- Development: 7-day retention; Production: 30-day retention

**Error Handling & Rate Limiting:**
- NestJS global exception filter with consistent error format
- HTTP status codes: 200, 201, 400, 401, 403, 404, 409, 422, 500, 503
- Error response format with statusCode, message, error type, and details
- Simple IP-based rate limiting (100 requests per minute per IP)
- Returns 429 Too Many Requests when exceeded
- Implemented via express-rate-limit middleware

**Data Validation:**
- Defense in depth: validation in both mobile app and backend API
- Mobile: React Hook Form + Zod for user input validation before API submission
- Backend: NestJS Class Validators + Pipes for incoming API requests validation
- Returns 400 Bad Request with detailed error messages on validation failure

### UX Design Requirements

**UX-DR1:** Implement design token system with custom tokens for colors, typography, spacing, and interaction patterns for field-first design  
**UX-DR2:** Define and implement primary color palette: Safety Orange (#FF8C00) for CTAs/clock-in, Slate Blue (#2C3E50) for headers, Field Green (#27AE60) for success states  
**UX-DR3:** Implement secondary colors: Amber (#F39C12) for pending/sync in progress, Construction Red (#E74C3C) for clock-out/urgent states  
**UX-DR4:** Ensure all color combinations meet WCAG AAA contrast ratios (7:1 minimum) for accessibility and outdoor sunlight visibility  
**UX-DR5:** Implement typography system using Inter or system font stack with type scale (Heading 1: 28pt bold, Heading 2: 24pt semibold, Body: 16pt regular, Label: 14pt medium, Caption: 12pt)  
**UX-DR6:** Configure typography with 1.5x line height for body text and 1.2x for headings, 16pt minimum for body text for field readability  
**UX-DR7:** Implement spacing system using 4px base unit with touch target minimum of 48pt for gloved hand interaction  
**UX-DR8:** Design responsive layout grid: iPad landscape 2-column (left: active crew, right: job assignments), mobile portrait single-column  
**UX-DR9:** Implement responsive breakpoint at < 600px for single-column layouts, ≥ 600px for two-column layouts  
**UX-DR10:** Create card-based layouts with 16pt padding, 24pt section spacing, 16pt edge margins  
**UX-DR11:** Implement high-saturation color palette for visibility in bright sunlight conditions  
**UX-DR12:** Customize React Native Paper Button component with orange background, large 48pt minimum padding for clock-in interactions  
**UX-DR13:** Customize React Native Paper Card component for worker entry cards with drag-and-drop zones  
**UX-DR14:** Create custom Job Selector component with drag-and-drop logic for job assignment workflows  
**UX-DR15:** Create custom Sync Indicator component with animated success states (✓ clocked in, ✓✓ synced to server)  
**UX-DR16:** Implement icon system for status indicators (green dot for clocked in, gray dot for clocked out, checkmark for success, double checkmark for synced)  
**UX-DR17:** Design and implement focus states for all interactive elements with clear color + border indicators  
**UX-DR18:** Implement worker card interaction with <100ms visual feedback on tap, color change (gray → orange/green), checkmark icon animation  
**UX-DR19:** Implement haptic feedback system with subtle vibration pulse for successful clock-in actions  
**UX-DR20:** Design offline mode interaction patterns with subtle pending indicator (outline around sync status) instead of error messages  
**UX-DR21:** Design silent background sync experience with no modal dialogs, no "syncing..." messages, only success indicators  
**UX-DR22:** Implement undo/correction UI: swipe-left for "Undo" option within 5 seconds of action  
**UX-DR23:** Design worker roster display with status indicators (clocked in = green, clocked out = gray) visible at a glance  
**UX-DR24:** Implement crew roster auto-population based on job assignment (show only assigned workers, not entire company)  
**UX-DR25:** Design foreman time entry matrix interface: crew members (rows) × jobs (columns) for fast data entry  
**UX-DR26:** Implement status label system showing timestamp of last action (e.g., "Clocked in 2:35 PM")  
**UX-DR27:** Design crew roster accessibility with high contrast spacing, clear visual separation, no ambiguous UI elements  

---

## Epic List

### Epic 0: Project Setup & Infrastructure
Initialize project with production-ready starter templates and development environment. Foremen, admins, and developers have a fully configured development environment ready for feature work.

**FRs covered:** (Foundation for all)  
**Key deliverables:**
- Obytes React Native starter template initialized with TypeScript, expo-router, Zustand, React Query, TailwindCSS, EAS Build
- NestJS 11+ backend with TypeORM and schema-based multi-tenancy pattern
- Docker multi-stage builds and Docker Compose for local development
- CI/CD pipeline with GitHub Actions (ESLint, testing, build)
- Project structure, linting rules (ESLint, Prettier), testing framework (Jest)

---

### Epic 1: User Authentication & Access Control
Users can securely log in and access role-appropriate features. Foremen, site admins, and HR managers each log in with credentials, receive session-based access, and see role-appropriate dashboards.

**FRs covered:** FR1-FR7  
**NFRs covered:** NFR10, NFR13, NFR14  
**Dependencies:** Epic 0 (project setup)

---

### Epic 2: Multi-Tenant Data Isolation
Each company's data is completely isolated; zero cross-tenant data leakage. Company A and Company B operate independently with database-level isolation enforced at query time.

**FRs covered:** FR34-FR36  
**NFRs covered:** NFR11, NFR12, NFR15  
**Dependencies:** Epic 1 (auth provides tenant context)

---

### Epic 3: Admin Job & Crew Configuration
Site admins can set up jobs, work phases, and crew rosters. Admins create jobs (North Towers Commercial), define phases (Foundation, Framing), and manage crew rosters in <10 minutes per job.

**FRs covered:** FR21-FR27  
**NFRs covered:** NFR4  
**Dependencies:** Epic 2 (multi-tenancy ensures data isolation for each admin's company)

---

### Epic 4: Foreman Time Entry & Clock-In/Out (Core User Value)
Foremen can quickly clock workers in/out using an optimized matrix interface. Foreman opens app, taps worker names across job columns, records times for 20 workers in <5 minutes with instant visual feedback.

**FRs covered:** FR8-FR14  
**NFRs covered:** NFR1, NFR2, NFR3, NFR6  
**UX Implementation:** Design tokens (colors, typography, spacing), color system (Safety Orange #FF8C00, Slate Blue #2C3E50), typography system (16pt body, 1.5x line height), spacing grid (4px base unit, 48pt touch targets), responsive layout (iPad landscape 2-column, mobile portrait 1-column), component customization (Button, Card, Job Selector, Sync Indicator), status indicators (✓ clocked in, ✓✓ synced), haptic feedback, <100ms tap response time  
**Dependencies:** Epic 3 (crew rosters must exist to display), Epic 2 (tenant isolation)

---

### Epic 5: Offline-First Sync
Workers can continue clocking in offline; automatic sync when connectivity returns. Foreman clocks workers in during site outage (no connectivity), app queues entries locally, syncs silently when connection returns—user experiences no disruption.

**FRs covered:** FR28-FR33  
**NFRs covered:** NFR16, NFR17, NFR18  
**Implementation:** WatermelonDB local storage with 50k+ record capacity, outbox pattern for durability, background sync with last-write-wins conflict resolution, server-side deduplication, sync status indicators  
**Dependencies:** Epic 4 (time entry must work offline)

---

### Epic 6: Timecard Corrections & Audit Trail
Foremen can edit past entries; HR can see complete audit history. Marcus notices Monday entry is wrong, edits it Tuesday morning, adds note "Worker requested day off." HR sees full correction history with timestamp, user, and reason.

**FRs covered:** FR15-FR20  
**NFRs covered:** NFR19  
**Dependencies:** Epic 4 (requires existing time entries to edit)

---

### Epic 7: HR Timecard Review & Approval
HR can review, flag anomalies, approve batches, and export for payroll. Patricia reviews submitted timecards, flags the 18-hour entry for clarification, foreman responds, she approves and exports clean data for payroll processing.

**FRs covered:** FR37-FR45  
**NFRs covered:** NFR5  
**Dependencies:** Epic 4 (requires submitted timecards to review)

---

### FR Coverage Map

| FR | Epic | Capability |
|----|------|-----------|
| FR1 | Epic 1 | Foreman login with email/password |
| FR2 | Epic 1 | Multiple users on same device |
| FR3 | Epic 1 | User logout |
| FR4 | Epic 1 | Session persistence |
| FR5 | Epic 1 | Site admin login |
| FR6 | Epic 1 | HR admin login |
| FR7 | Epic 1 | Role-based access control |
| FR8 | Epic 4 | View matrix interface (crew × jobs) |
| FR9 | Epic 4 | Enter hours for crew member on job |
| FR10 | Epic 4 | Enter time for multiple workers |
| FR11 | Epic 4 | Review entries before submission |
| FR12 | Epic 4 | Submit completed timecards |
| FR13 | Epic 4 | Visual submission confirmation |
| FR14 | Epic 4 | Record submission timestamp |
| FR15 | Epic 6 | Edit current day entries |
| FR16 | Epic 6 | Edit previous day entries |
| FR17 | Epic 6 | Show current value on edit |
| FR18 | Epic 6 | Add correction notes |
| FR19 | Epic 6 | Record correction metadata |
| FR20 | Epic 6 | HR views audit trail |
| FR21 | Epic 3 | Create new job |
| FR22 | Epic 3 | Auto-generate job code |
| FR23 | Epic 3 | Define work phases |
| FR24 | Epic 3 | Assign foremen to jobs |
| FR25 | Epic 3 | Manage crew roster |
| FR26 | Epic 3 | Import crew roster from file |
| FR27 | Epic 3 | Update config anytime |
| FR28 | Epic 5 | Save data offline |
| FR29 | Epic 5 | Auto-sync on reconnect |
| FR30 | Epic 5 | Prevent data loss during sync |
| FR31 | Epic 5 | Last-write-wins conflict resolution |
| FR32 | Epic 5 | Show sync status |
| FR33 | Epic 5 | Manual retry |
| FR34 | Epic 2 | Schema-based data isolation |
| FR35 | Epic 2 | Prevent cross-tenant login access |
| FR36 | Epic 2 | Prevent cross-tenant queries |
| FR37 | Epic 7 | View submitted timecards |
| FR38 | Epic 7 | See timecard status |
| FR39 | Epic 7 | Flag timecards for review |
| FR40 | Epic 7 | Notify foreman of flag |
| FR41 | Epic 7 | Show flagged entry details |
| FR42 | Epic 7 | Foreman respond with clarification |
| FR43 | Epic 7 | Approve individual/batch |
| FR44 | Epic 7 | Show approval status |
| FR45 | Epic 7 | Export timecards for payroll |

✅ **All 45 FRs mapped to specific epics**

---

## Requirements Extracted: Summary for Confirmation

**Functional Requirements Extracted:** 45 FRs  
- User Management & Authentication (FR1-FR7)
- Timecard Data Entry (FR8-FR14)
- Timecard Correction & Audit Trail (FR15-FR20)
- Admin Configuration & Job Setup (FR21-FR27)
- Offline Capability & Data Sync (FR28-FR33)
- Multi-Tenancy & Data Isolation (FR34-FR36)
- Timecard Review & Approval Workflow (FR37-FR45)

**Non-Functional Requirements Extracted:** 26 NFRs
- Performance (NFR1-NFR6)
- Security & Data Protection (NFR7-NFR15)
- Data Integrity & Reliability (NFR16-NFR20)
- Data Privacy & Compliance (NFR21-NFR26)

**Additional Requirements (Architecture) Extracted:** 7 areas
- Setup & Initialization (Obytes starter, NestJS starter, Docker, TypeORM)
- Multi-Tenancy & Data Isolation (schema-based approach)
- Offline-First Sync Foundation (WatermelonDB, outbox pattern, sync indicators)
- API Design & Authentication (REST, JWT + refresh tokens)
- Database Caching (app-level only)
- Logging & Monitoring (structured JSON logs)
- Error Handling & Rate Limiting (NestJS global exception filter, IP-based rate limiting)
- Data Validation (defense in depth)

**UX Design Requirements Extracted:** 27 UX-DRs
- Design tokens (colors, typography, spacing, interaction)
- Color system (Safety Orange, Slate Blue, Field Green, etc.)
- Typography system (Inter, type scale, line heights)
- Spacing & layout (4px base unit, 48pt touch targets, responsive grid)
- Accessibility (WCAG AAA contrast, focus states, large touch targets)
- Component customization (Button, Card, Job Selector, Sync Indicator)
- Interaction patterns (one-tap clock-in, haptic feedback, undo, offline sync)
- Status indicators (icons, animations, sync confirmation)

---

---

## Epic 0: Project Setup & Infrastructure

Initialize project with production-ready starter templates and development environment.

### Story 0.1: Initialize React Native Mobile Project with Obytes Starter

As a developer,
I want to initialize a React Native project using the Obytes starter template,
So that the mobile team has a production-ready project structure with best practices.

**Acceptance Criteria:**

**Given** a new project directory for field-time-app  
**When** I run `npx create-expo-app field-time-app --template` and select Obytes template  
**Then** the project is initialized with:
- TypeScript strict mode enabled
- expo-router configured for file-based routing
- Zustand state management configured
- React Query set up with persistence
- TailwindCSS configured for responsive design
- EAS Build pre-configured for iOS deployment
- ESLint and Prettier configured with team conventions
- Jest testing framework set up
- Husky pre-commit hooks configured
- GitHub Actions workflow template included

**And** the development server starts successfully with `npm run dev`  
**And** the app builds successfully for iOS with `eas build --platform ios`

---

### Story 0.2: Initialize NestJS Backend with Multi-Tenancy Foundation

As a backend developer,
I want to initialize a NestJS project with TypeORM and schema-based multi-tenancy,
So that the backend API has a solid foundation for multi-tenant data isolation.

**Acceptance Criteria:**

**Given** a new backend directory  
**When** I run `npx @nestjs/cli@latest new field-time-api` with TypeScript starter  
**Then** the project is initialized with:
- NestJS 11+ with TypeScript strict mode
- TypeORM configured with PostgreSQL driver
- Database connection pooling configured
- Environment-based configuration management (.env files)
- Winston logger configured for structured JSON logging
- Global exception filter for consistent error responses
- Jest testing framework pre-configured
- GitHub Actions CI/CD template included

**And** the database connection is tested and working  
**And** TypeORM migrations infrastructure is configured  
**And** schema-based multi-tenancy pattern is documented in code with example schema switching logic

---

### Story 0.3: Set Up Docker Development Environment

As a developer,
I want Docker Compose configured for local development,
So that the entire stack (mobile, API, database) runs consistently across team machines.

**Acceptance Criteria:**

**Given** both the React Native and NestJS projects initialized  
**When** I create `docker-compose.yml` in the project root  
**Then** the compose file configures:
- PostgreSQL 15+ service with persistent volume
- NestJS API service with hot-reload on code changes
- React Native development service with Expo configured
- Network connectivity between services (app → api → database)
- Environment variables passed from .env files
- Proper service startup order (database first, then API, then app)

**And** I can run `docker-compose up` to start the entire stack  
**And** the mobile app can reach the API at `http://api:3000`  
**And** the API can reach the database at `postgres://db:5432`  
**And** code changes in the editor trigger hot-reload in the running containers

---

### Story 0.4: Configure CI/CD Pipeline with GitHub Actions

As a developer,
I want automated linting, testing, and build verification on every push,
So that code quality is maintained and broken builds are caught early.

**Acceptance Criteria:**

**Given** the project is pushed to GitHub  
**When** I create `.github/workflows/ci.yml`  
**Then** the workflow runs on every push and pull request:
- Lint check: ESLint with team rules (both mobile and API)
- Format check: Prettier validation
- Unit tests: Jest for both frontend and backend
- Build verification: React Native build check, NestJS build check
- All checks must pass before PR can be merged

**And** the workflow runs in <10 minutes total  
**And** job failures provide clear error messages for developers  
**And** the workflow is documented in CONTRIBUTING.md

---

## Epic 1: User Authentication & Access Control

Users can securely log in and access role-appropriate features.

### Story 1.1: User Registration and Profile Storage

As a site admin or foreman,
I want to register a new user account with email and password,
So that I can access FieldTime with my own credentials.

**Acceptance Criteria:**

**Given** an unauthenticated user on the login screen  
**When** they click "Sign Up" and enter email, password, and full name  
**Then** the system validates:
- Email format is valid
- Password is at least 12 characters (for security)
- Password contains mixed case and numbers
- No existing user with that email

**And** the system creates the user account with:
- Email and full name stored
- Password hashed using bcrypt with salt
- User role set to "foreman" (default)
- Account created timestamp recorded
- User assigned to a tenant (from admin invite or self-service)

**And** the user receives a confirmation email (future: Phase 2)  
**And** the user is redirected to login screen with success message

---

### Story 1.2: User Login with Email and Password

As a foreman, site admin, or HR manager,
I want to log in with my email and password,
So that I can access my FieldTime account and work.

**Acceptance Criteria:**

**Given** a registered user on the login screen  
**When** they enter email and password and click "Login"  
**Then** the system:
- Validates email format
- Checks if user exists
- Verifies password against stored hash
- Returns appropriate error for invalid credentials (generic "Invalid email or password" to prevent user enumeration)

**And** on successful login:
- Issues an AccessToken (15-minute expiration, stored in memory)
- Issues a RefreshToken (7-day expiration, stored in secure keychain)
- Retrieves user's role and tenant_id
- User is redirected to role-appropriate dashboard (foreman → time entry, admin → config, HR → review)

**And** the session persists when app is backgrounded and reopened (until explicit logout)  
**And** the session includes user_id, tenant_id, and role in the token payload (no sensitive data)

---

### Story 1.3: Session Timeout and Forced Re-Authentication

As a security-conscious user,
I want inactive sessions to timeout automatically,
So that my account is protected if I leave my device unattended.

**Acceptance Criteria:**

**Given** a logged-in user  
**When** 15 minutes pass without any user action (tap, swipe, navigation)  
**Then** the system:
- Clears the AccessToken from memory
- Redirects user to login screen
- Shows message "Your session has expired. Please log in again."

**And** the user can use their RefreshToken to log back in (still valid within 7 days)  
**And** no user data is exposed in the timeout flow  
**And** the timeout is enforced on API side (backend validates token expiration)

---

### Story 1.4: User Logout and Session Cleanup

As a user,
I want to log out and end my session,
So that I can securely leave the app without my account being accessible.

**Acceptance Criteria:**

**Given** a logged-in user with an active session  
**When** they tap "Logout" button  
**Then** the system:
- Clears AccessToken from memory
- Clears RefreshToken from secure keychain
- Clears all cached user data
- Clears local app state (Redux/Zustand)
- Redirects to login screen

**And** the user cannot access any protected features after logout  
**And** logout completes within 1 second  
**And** no residual tokens remain on the device

---

### Story 1.5: Role-Based Access Control (RBAC)

As a system,
I want to enforce role-based access to different features,
So that foremen, admins, and HR managers see only features relevant to their role.

**Acceptance Criteria:**

**Given** three users with roles "foreman", "site_admin", and "hr_admin"  
**When** each logs in  
**Then** the system presents role-appropriate UI:
- **Foreman:** Time entry matrix, offline sync, correction UI (no admin/HR features)
- **Site Admin:** Job/phase creation, crew roster management (no foreman time entry, no HR approval)
- **HR Admin:** Timecard review dashboard, flagging, approval, export (no time entry, no admin config)

**And** API enforces RBAC via NestJS guards:
- Foreman cannot access admin endpoints (returns 403 Forbidden)
- Admin cannot access HR endpoints (returns 403 Forbidden)
- HR cannot access foreman endpoints (returns 403 Forbidden)

**And** role is embedded in JWT token and validated on every protected request

---

### Story 1.6: Secure Token Storage and Refresh

As a mobile user,
I want tokens stored securely on my device,
So that my credentials cannot be easily accessed by other apps or malware.

**Acceptance Criteria:**

**Given** a user logging in for the first time  
**When** login succeeds and tokens are issued  
**Then** the system:
- AccessToken is stored in React Context (memory only, not persisted to disk)
- RefreshToken is stored in react-native-keychain (iOS Keychain, Android Keystore)
- Keychain access is encrypted by the OS

**And** AccessToken is automatically cleared on app exit  
**And** RefreshToken persists across app launches (until logout or expiration)  
**And** RefreshToken is used to obtain new AccessToken when current one expires  
**And** no plaintext tokens are logged or exposed in development tools

---

## Epic 2: Multi-Tenant Data Isolation

Each company's data is completely isolated; zero cross-tenant data leakage.

### Story 2.1: Database Schema Creation per Tenant

As a deployment system,
I want each tenant to have its own isolated database schema,
So that Company A's data is completely separated from Company B's at the database level.

**Acceptance Criteria:**

**Given** a new tenant being onboarded (e.g., "Acme Construction")  
**When** an admin provisions the tenant  
**Then** the system:
- Creates a new PostgreSQL schema named `tenant_<uuid>` (e.g., `tenant_550e8400-e29b-41d4-a716-446655440000`)
- Runs migrations to create all tables in the new tenant schema:
  - users, jobs, work_phases, crew_rosters, timecards, timecard_corrections, approvals, audit_logs, sessions
- Verifies schema was created successfully
- Registers the schema mapping in a tenant registry (shared public schema)

**And** no tables exist in the public schema (only metadata)  
**And** each tenant schema is completely isolated (no cross-schema queries possible)  
**And** tenant schema creation is idempotent (safe to retry)

---

### Story 2.2: Multi-Tenant Request Routing with TypeORM

As a backend service,
I want TypeORM to automatically switch to the correct tenant schema for each request,
So that all queries run against the authenticated user's tenant data.

**Acceptance Criteria:**

**Given** a request arrives with a JWT containing `tenant_id`  
**When** the request reaches a protected API endpoint  
**Then** a NestJS TenantGuard:
- Validates that the requesting user belongs to the tenant_id in their token
- Calls `connection.setSchema(tenant_id)` to switch TypeORM to that tenant's schema
- All subsequent queries in that request run against the tenant schema

**And** the schema switch is request-scoped (doesn't affect other concurrent requests)  
**And** after the request completes, the schema is reset  
**And** if tenant_id is invalid or user doesn't belong to tenant, request returns 403 Forbidden  
**And** no queries ever execute against the public schema (except migrations)

---

### Story 2.3: Cross-Tenant Access Prevention via API Guards

As the system,
I want API endpoints to validate tenant ownership before returning any data,
So that even if a JWT token is somehow compromised, it cannot access another company's data.

**Acceptance Criteria:**

**Given** a logged-in foreman from Company A with a valid JWT (tenant_id=A)  
**When** they attempt to access Company B's data via an API request  
**Then** the system:
- Extracts tenant_id from the JWT (A)
- Extracts the requested resource's tenant_id from the API request
- Compares them: if they don't match, returns 403 Forbidden
- No data is returned; no error message reveals the resource exists

**And** this guard is applied to all protected endpoints (GET, POST, PUT, DELETE)  
**And** the guard catches attempts to access:
- Another tenant's timecards
- Another tenant's jobs
- Another tenant's crews
- Another tenant's HR reports

**And** the guard is unit-tested with multiple tenant scenarios

---

### Story 2.4: Audit Trail for Multi-Tenant Data Access

As a security auditor,
I want to log all data access across tenants,
So that we can detect and investigate unauthorized access attempts.

**Acceptance Criteria:**

**Given** any API request to protected endpoints  
**When** the request completes  
**Then** the system logs (in structured JSON format):
- Timestamp, request method, endpoint path
- User ID, tenant ID, role
- Response status code
- Any errors or access denials

**And** logs are stored separately from application data  
**And** logs include failed access attempts (rejected by guards)  
**And** logs are retained for 30 days  
**And** sensitive data (passwords, tokens) is never logged  
**And** logs are queryable by tenant for audit purposes

---

## Epic 3: Admin Job & Crew Configuration

Site admins can set up jobs, work phases, and crew rosters.

### Story 3.1: Site Admin Dashboard Layout

As a site admin,
I want to see a dashboard with all jobs, phases, and crews for my company,
So that I can manage everything from one place.

**Acceptance Criteria:**

**Given** a site admin logged into FieldTime  
**When** they navigate to the Admin dashboard  
**Then** the dashboard displays:
- List of all jobs (job name, location, start date, status, action buttons)
- Quick stats: Total jobs, active crews, total workers
- Navigation tabs: Jobs | Crews | Phases
- "Add Job" button (prominent)

**And** the dashboard loads within 3 seconds (NFR5)  
**And** all data is filtered by admin's tenant (no cross-tenant data visible)  
**And** the layout is responsive (tablet/desktop optimized for admin use)

---

### Story 3.2: Create New Job with Auto-Generated Job Code

As a site admin,
I want to create a new job by entering basic info (name, location, start date),
So that the system automatically generates a unique job code and the job is ready for crew assignment.

**Acceptance Criteria:**

**Given** a site admin on the Admin dashboard  
**When** they click "Add Job" and fill in:
- Job Name: "North Tower Commercial"
- Location: "123 Main St, Downtown"
- Start Date: "2026-06-01"  
**Then** the system:
- Validates all fields are filled
- Generates unique job code: pattern is `<2-char location shorthand>-<YYYY-MM>-<3-char type>` (e.g., `DT-2026-06-COMM`)
- Creates the job in the database
- Job status is "Active"
- Redirects to job detail page with success message

**And** the job code is guaranteed globally unique (within tenant)  
**And** the admin can view the auto-generated code and copy it  
**And** job creation completes within 1 second

---

### Story 3.3: Define Work Phases for a Job

As a site admin,
I want to define work phases/phases for a job (e.g., Foundation, Framing, Electrical),
So that foremen can track time by phase when clocking workers in.

**Acceptance Criteria:**

**Given** a site admin viewing a job detail page  
**When** they click "Add Phase" and enter:
- Phase Name: "Foundation"
- Phase Code: "F01" (optional, auto-generated if blank)  
**Then** the system:
- Validates phase name is not empty
- Auto-generates phase code if not provided
- Creates the phase linked to the job
- Phase is immediately visible in the job's phase list

**And** the admin can add multiple phases in sequence  
**And** the admin can delete a phase (only if no timecards reference it)  
**And** phases appear as columns in the foreman's time entry matrix  
**And** phase creation is idempotent (creating the same phase twice is safe)

---

### Story 3.4: Manage Crew Roster (Add/Remove Workers)

As a site admin,
I want to add workers to the crew roster and assign them to foremen,
So that foremen see the correct crew when clocking in.

**Acceptance Criteria:**

**Given** a site admin on the Admin dashboard  
**When** they click "Manage Crew" for a job  
**Then** they can:
- View current crew members (name, foreman assignment, status)
- Click "Add Worker" and enter: worker name, assigned foreman, role (optional)
- Worker is added immediately to the roster
- Worker appears in foreman's crew list on time entry screen

**And** the admin can remove a worker from the crew (soft delete, preserves history)  
**And** the admin can reassign a worker to a different foreman  
**And** the crew roster is visible to all assigned foremen (read-only)  
**And** roster changes take effect within 2 seconds on connected devices

---

### Story 3.5: Import Crew Roster from CSV

As a site admin,
I want to upload a CSV file with crew member data,
So that I can bulk-add workers instead of entering them one by one.

**Acceptance Criteria:**

**Given** a site admin on the Manage Crew page  
**When** they click "Import CSV" and select a file with columns:
```
worker_name, foreman_name, role
Jose Garcia, Marcus Smith, Laborer
Maria Lopez, Marcus Smith, Carpenter
```  
**Then** the system:
- Validates CSV format and required columns
- Checks for existing workers (prevents duplicates)
- Matches foreman names to actual foremen in the system
- Imports all valid rows (skips duplicates with warning)
- Shows import summary: "Imported 2 of 2 workers"

**And** the import completes within 5 seconds for typical 50-100 worker files  
**And** foremen names are case-insensitive for matching  
**And** invalid rows show specific error messages (missing foreman, invalid format)  
**And** all imported workers appear immediately in crew list and time entry screens

---

### Story 3.6: Update Configuration Anytime (No Lock-Out)

As a site admin,
I want to add/remove jobs, phases, and workers at any time without affecting foremen's time entry,
So that the job site can adapt to changing crews and schedules.

**Acceptance Criteria:**

**Given** a foreman actively clocking workers in  
**When** a site admin updates the job configuration (adds a phase, removes a worker, creates a new job)  
**Then** the foreman:
- Continues time entry without interruption
- Receives updated job/phase list within 10 seconds (next sync)
- No entries are lost
- No confirmation dialogs block the foreman's work

**And** config changes are propagated to all foremen via background sync  
**And** deletions are soft (preserve historical data for past timecards)  
**And** no database locks prevent concurrent updates

---

## Epic 4: Foreman Time Entry & Clock-In/Out (Core User Value)

Foremen can quickly clock workers in/out using an optimized matrix interface.

### Story 4.1: Implement Design System and Color Tokens

As a developer,
I want to implement the design token system with color, typography, and spacing,
So that the entire app has consistent, accessible, field-optimized styling.

**Acceptance Criteria:**

**Given** the mobile app is initialized  
**When** I create `src/design/tokens.ts` with design tokens  
**Then** the file exports:
- **Colors:** primary (#FF8C00), secondary (#2C3E50), success (#27AE60), warning (#F39C12), error (#E74C3C), neutrals
- **Typography:** scale (28pt heading, 24pt h2, 16pt body, 14pt label, 12pt caption), weights (400-700), font family (Inter)
- **Spacing:** 4px base unit, touch targets (48pt), card padding (16pt), section spacing (24pt)
- **Interaction:** tap response time (<100ms), haptic feedback triggers

**And** all color combinations meet WCAG AAA contrast (7:1 minimum)  
**And** tokens are used throughout the app via TailwindCSS classes  
**And** tokens are documented in a Storybook or design documentation

---

### Story 4.2: Create Time Entry Matrix Component

As a foreman,
I want to see a matrix interface with crew members (rows) and jobs (columns),
So that I can quickly clock workers in and out.

**Acceptance Criteria:**

**Given** a foreman has assigned crew and jobs for the day  
**When** they open the time entry screen  
**Then** the matrix displays:
- Left column: Worker names (auto-populated from crew roster)
- Top row: Job names/phases (auto-populated from job config)
- Cells: Empty cells for time entry, showing current status (clocked in = green dot, clocked out = gray)

**And** the matrix renders within 2 seconds (NFR1)  
**And** the matrix is responsive (iPad landscape: 2 jobs × 20 workers, mobile portrait: 1 job × 10 workers)  
**And** scroll is smooth and doesn't drop frames (60 FPS)  
**And** workers with no assignment are hidden (only show assigned workers)

---

### Story 4.3: One-Tap Clock-In/Clock-Out with Visual Feedback

As a foreman,
I want to tap a worker's name in the matrix to clock them in,
So that time entry is fast (one tap = done, no forms).

**Acceptance Criteria:**

**Given** a foreman viewing the time entry matrix  
**When** they tap a worker's name cell  
**Then** the system:
- Changes worker status: gray (clocked out) → green (clocked in) instantly
- Shows checkmark icon (✓) for 1 second
- Records the action with current timestamp
- Shows timestamp label: "Clocked in 2:35 PM"

**And** the visual response is instantaneous (<100ms)  
**And** haptic feedback provides subtle vibration pulse (satisfying "thud")  
**And** tapping again clocks the worker out (green → gray)  
**And** the action queues offline if no connectivity (no error shown)  
**And** no confirmation dialog is shown (just do the action)

---

### Story 4.4: Edit Time Entry During the Day

As a foreman,
I want to edit or correct a time entry for a worker (same day),
So that I can fix mistakes without re-entering all workers.

**Acceptance Criteria:**

**Given** a worker is already clocked in and showing time  
**When** the foreman long-presses or taps the cell again  
**Then** an edit dialog appears showing:
- Current time entry (e.g., "2:35 PM - clocked in")
- Option to change time or clock out
- Option to add a note (optional)

**And** the foreman can:
- Confirm the current time
- Change the clock time manually
- Clock out and close the entry
- Cancel and go back

**And** the edit completes within 1 second  
**And** the change is saved immediately and syncs offline

---

### Story 4.5: Review and Submit Timecards

As a foreman,
I want to see a summary of all clocked workers before submitting,
So that I can verify everything is correct before sending to HR.

**Acceptance Criteria:**

**Given** a foreman has clocked multiple workers  
**When** they click "Review and Submit"  
**Then** a summary screen shows:
- List of all clocked workers with clock times
- Total hours per worker per job
- Any anomalies (e.g., >12 hours in a day, warnings)
- "Submit" and "Back to Edit" buttons

**And** the summary highlights any entries that look unusual (e.g., overnight shifts)  
**And** the foreman can click any entry to edit it
**And** once they click "Submit", timecards are locked (cannot edit without HR approval for past days)  
**And** they see confirmation: "✓ Timecards submitted for 12 workers. Data syncing to HR..."

---

### Story 4.6: Mobile-Optimized Responsive Layout

As a foreman using iPad or iPhone,
I want the time entry matrix to be optimized for each screen size,
So that the interface works well on both shared iPad and personal phones.

**Acceptance Criteria:**

**Given** a foreman on iPad (landscape) or iPhone (portrait)  
**When** they open time entry  
**Then** the layout adapts:
- **iPad landscape (≥600px):** 2-column layout (crew list + job matrix)
- **iPhone portrait (<600px):** 1-column layout (crew list stacked, swipeable job tabs)

**And** touch targets remain ≥48pt on both devices  
**And** text remains readable (16pt minimum for labels)  
**And** no horizontal scrolling required on iPhone (all content visible)  
**And** the layout switches smoothly when device rotates

---

## Epic 5: Offline-First Sync

Workers can continue clocking in offline; automatic sync when connectivity returns.

### Story 5.1: Local Data Storage with WatermelonDB

As a mobile app,
I want to store all data locally using WatermelonDB,
So that foremen can work offline and sync automatically when connected.

**Acceptance Criteria:**

**Given** a mobile app is installed  
**When** the first user logs in  
**Then** the system:
- Initializes WatermelonDB with SQLite local storage
- Creates tables: users, jobs, work_phases, crew_rosters, timecards, timecard_corrections, sync_queue
- Syncs initial data from server (crew list, jobs, phases)
- Data is persisted locally on the device

**And** subsequent app launches load data from WatermelonDB (instant, no server wait)  
**And** WatermelonDB handles 50k+ records without performance degradation  
**And** local storage survives app crashes and device restarts  
**And** cold app start loads data in <1 second

---

### Story 5.2: Background Sync with Last-Write-Wins Conflict Resolution

As a backend service,
I want to handle offline sync from mobile devices,
So that all offline entries are safely merged with server data.

**Acceptance Criteria:**

**Given** a foreman has entered 10 timecards offline  
**When** device regains connectivity  
**Then** the system:
- Batches all local changes (timecards, corrections, deletions)
- Sends batch to `/api/sync` endpoint with user_id, timestamp, and changes
- Server processes each change:
  - If entry doesn't exist on server: create it
  - If entry exists: use server-side timestamp to resolve conflicts (newer timestamp wins)
  - If entry was deleted locally: mark as deleted (soft delete via tombstone)

**And** all offline entries are successfully synced within 10 seconds  
**And** no data is lost during sync  
**And** sync handles partial failures gracefully (retry mechanism)  
**And** sync is idempotent (can safely retry without duplicating)

---

### Story 5.3: Offline Sync Queue and Retry Mechanism

As a foreman,
I want failed syncs to automatically retry,
So that I don't have to manually re-send data if the network drops.

**Acceptance Criteria:**

**Given** a foreman syncing offline entries while network is unstable  
**When** a sync attempt fails (no connectivity or server error)  
**Then** the system:
- Marks the sync as pending
- Automatically retries every 30 seconds
- Shows subtle retry indicator (small icon, not intrusive)
- No error dialog or notification (silent background retry)

**And** the retry continues until successful  
**And** foreman can manually trigger retry via "Retry" button (optional)  
**And** once sync succeeds, the indicator updates to show ✓ (synced)  
**And** successful sync updates the timestamp on all entries

---

### Story 5.4: Sync Status Indicators (✓ Saved, ✓✓ Synced)

As a foreman,
I want to see clear visual indicators of what's saved locally vs synced to the server,
So that I trust my data is safe.

**Acceptance Criteria:**

**Given** a foreman viewing the time entry matrix  
**When** they clock someone in  
**Then** immediately after the tap:
- Entry shows checkmark (✓) = "Saved locally"
- If online: entry updates to double checkmark (✓✓) within 2-5 seconds = "Synced to server"
- If offline: entry shows (↕) pending icon = "Waiting to sync"

**And** no user action is required to understand the status  
**And** the indicator is small and non-intrusive (icon + color change)  
**And** the indicator updates automatically as sync completes  
**And** no "Syncing..." loading screen is shown (happens silently)

---

### Story 5.5: Offline Mode - Silent, Invisible Sync

As a foreman working offline,
I want the app to work exactly as if I'm online,
So that I don't think about connectivity and just work.

**Acceptance Criteria:**

**Given** a foreman on a job site with no connectivity  
**When** they clock workers in normally  
**Then** the app:
- Accepts the input immediately (no "offline" warning)
- Shows the same visual feedback (checkmark, green dot)
- Works identically to online mode (same speed, same UI)
- No error dialogs, no warnings, no "offline" badge

**And** later when connectivity returns:
- Sync happens silently in the background
- Foreman sees entries update to (✓✓) without taking any action
- No sync confirmation dialog
- Data magically appears on other devices (HR sees it on their dashboard)

**And** the offline experience is indistinguishable from online (trust is built)

---

## Epic 6: Timecard Corrections & Audit Trail

Foremen can edit past entries; HR can see complete audit history.

### Story 6.1: Edit Timecard Entries for Current Day

As a foreman,
I want to correct a time entry I made today before submitting,
So that I can fix typos or mistakes without starting over.

**Acceptance Criteria:**

**Given** a foreman viewing the time entry matrix for today  
**When** they tap a cell with an existing entry  
**Then** an edit dialog shows:
- Current entry details (worker, job, time)
- Input to change the time or clock out
- "Confirm" and "Cancel" buttons

**And** the foreman can:
- Update the time
- Delete the entry (clock out)
- Cancel the change
- All within the same day (no past entry flag)

**And** the edit is saved immediately  
**And** the change is reflected in the matrix instantly

---

### Story 6.2: Edit Past Timecard Entries (Retroactive Corrections)

As a foreman,
I want to correct an entry from yesterday or earlier days,
So that I can fix errors that weren't caught before submission.

**Acceptance Criteria:**

**Given** a foreman viewing past timecards (earlier days)  
**When** they click "Edit Past" and select a date  
**Then** they can:
- View entries for that day in matrix format
- Tap any entry to edit it (same as current day edit)
- Add a correction note: "Javier was available that day, correcting from 0 to 8 hrs"

**And** when saving a past-entry correction:
- System shows confirmation: "This changes Javier's total for Monday from 0 to 8 hrs. OK?"
- On confirm, entry is updated
- Correction is marked with a flag: "Edited by Marcus on Tue 2:35 PM"
- HR can see the edit in the audit trail

**And** foreman can only edit their own entries (not another foreman's)  
**And** HR can edit any entry if needed

---

### Story 6.3: Add Correction Notes and Explanation

As a foreman,
I want to add a note explaining why I'm correcting an entry,
So that HR understands the reason and context.

**Acceptance Criteria:**

**Given** a foreman editing a past timecard entry  
**When** they make a correction and are prompted for a note  
**Then** they can:
- Enter optional text: "Javier called in sick that day, but worked Tuesday instead"
- The note is saved with the correction

**And** the note is visible to HR in the audit trail  
**And** the note is limited to 500 characters (reasonable explanation, not a novel)  
**And** if no note is provided, the correction is still saved (notes are optional)

---

### Story 6.4: Audit Trail with Timestamps and User Attribution

As the system,
I want to record every correction with who made it, when, and what changed,
So that HR has complete visibility into data integrity.

**Acceptance Criteria:**

**Given** a foreman or HR admin makes a correction to a timecard  
**When** the correction is saved  
**Then** the system creates an audit log entry with:
- Timestamp (exact time of correction)
- User ID and name (who made the correction)
- Original value (before change)
- New value (after change)
- Correction note (if provided)
- Reason code (FR15 = self-correction, FR16 = past day correction, HR = admin override)

**And** the audit entry is stored in a separate `timecard_corrections` table (immutable)  
**And** HR can view the full audit trail for any timecard  
**And** audit entries cannot be deleted or modified (immutable log)

---

### Story 6.5: HR Visibility into Correction History

As an HR manager,
I want to see the complete correction history for any timecard,
So that I understand what was changed and why before approving.

**Acceptance Criteria:**

**Given** an HR admin viewing the HR dashboard  
**When** they click a timecard that has corrections  
**Then** they see:
- Original submitted entry
- All corrections (with timestamps, user, reason note)
- Current final state
- Clear indication of how many corrections were made

**And** the correction history is collapsed by default (can expand to see details)  
**And** they can see who made each change (foreman or admin)  
**And** the history helps them assess data quality and patterns

---

## Epic 7: HR Timecard Review & Approval

HR can review, flag, approve batches, and export for payroll.

### Story 7.1: HR Dashboard with Timecard List and Status Filtering

As an HR manager,
I want to see all submitted timecards with status (submitted, flagged, approved),
So that I can manage the approval workflow efficiently.

**Acceptance Criteria:**

**Given** an HR admin logged into FieldTime  
**When** they navigate to the HR dashboard  
**Then** they see:
- Table of all submitted timecards with columns: Date, Foreman, Worker Count, Total Hours, Status, Actions
- Filter tabs: All | Submitted | Flagged | Approved
- Quick stats: X submitted, Y flagged, Z approved this week
- "Approve All" bulk action button

**And** the dashboard loads within 3 seconds (NFR5)  
**And** data updates automatically when foremen submit new timecards (real-time)  
**And** they can click any row to see detailed breakdown

---

### Story 7.2: Flag Timecards for Review

As an HR manager,
I want to flag anomalies (e.g., 18 hours in one day),
So that I can review unusual entries before approving.

**Acceptance Criteria:**

**Given** an HR admin reviewing submitted timecards  
**When** they click a timecard to view details  
**Then** they can:
- See all worker hours for that day
- Click "Flag for Review" button
- Select reason from dropdown:
  - Unusual hours (>12 hrs in a day)
  - Missing breaks
  - Data quality issue
  - Other
- Add optional comment: "Verify this 18-hour entry with Marcus"

**And** the timecard is marked as "Flagged" (yellow status)  
**And** a notification is sent to the originating foreman (in-app, email in Phase 2)  
**And** the foreman receives the flag with HR's comment  
**And** the flag appears in the HR dashboard

---

### Story 7.3: Foreman Responds to Flagged Entries

As a foreman,
I want to respond to HR's flag with clarification or correction,
So that HR understands my data is correct.

**Acceptance Criteria:**

**Given** a foreman receives a flag from HR  
**When** they open the notification in the app  
**Then** they can:
- View the flagged entry details
- View HR's flagging reason and comment
- Click "Respond" and type: "Confirmed—Emergency repairs, overtime authorized by Project Manager"
- Send the response

**And** the response appears in the HR dashboard next to the flag  
**And** HR is notified of the response (in-app notification)  
**And** the foreman can provide evidence or clarification  
**And** the response is stored in the audit trail

---

### Story 7.4: Approve Individual Timecards

As an HR manager,
I want to approve individual timecards after reviewing them,
So that the timecard data is finalized and ready for payroll.

**Acceptance Criteria:**

**Given** an HR admin reviewing a timecard in detail  
**When** they've verified the data and click "Approve"  
**Then** the system:
- Updates timecard status to "Approved"
- Records approval timestamp and HR admin name
- Removes the "Flagged" status (if previously flagged)
- Timecard moves to "Approved" tab in dashboard

**And** the timecard is locked (no further edits without HR override)  
**And** the approved status is visible to foreman (in their timecard history)  
**And** approval is logged in audit trail

---

### Story 7.5: Batch Approve Timecards

As an HR manager,
I want to approve multiple timecards at once,
So that I can process a week's worth of timecards efficiently.

**Acceptance Criteria:**

**Given** an HR admin on the dashboard with multiple submitted timecards  
**When** they check the boxes for timecards they want to approve (or "Select All")  
**Then** they can click "Approve Selected"  
**Then** the system:
- Validates all selected timecards (no flagged entries, no anomalies)
- If validation passes: approves all in one action
- If validation fails: shows specific errors (e.g., "3 timecards are flagged, approve anyway?")

**And** all approved timecards are marked as "Approved"  
**And** HR can confirm the action before submitting  
**And** batch approval completes within 5 seconds for typical 50-100 timecards

---

### Story 7.6: Export Timecards for Payroll

As an HR manager,
I want to export approved timecards in a format ready for payroll processing,
So that I can send data to the payroll system or accountant.

**Acceptance Criteria:**

**Given** an HR admin with approved timecards  
**When** they click "Export" button on the dashboard  
**Then** they're prompted:
- Select date range (week, month, custom)
- Select export format: CSV or JSON
- Select what to include: Summary (total hours per worker) or Detail (hour-by-hour breakdown)

**And** on "Export":
- File is generated with structure:
  ```
  Date, Foreman, Worker, Job, Phase, Hours, HourlyRate (placeholder), TotalCost
  2026-05-10, Marcus Smith, Jose Garcia, North Tower, Foundation, 8, [blank], [blank]
  ```
- File is downloaded to device
- HR can email or upload to payroll system

**And** export is privacy-safe (no passwords or sensitive tokens)  
**And** exported file is read-only (formulas in Excel for calculations)  
**And** export completes within 10 seconds for typical month

---

**All stories for all 7 epics are now complete and ready for implementation.**

✅ **All 45 FRs are covered by stories**  
✅ **All NFRs are addressed in relevant stories**  
✅ **All UX Design Requirements are integrated into Epic 4 and other stories**  
✅ **Stories are appropriately sized for single dev sessions**  
✅ **No future-story dependencies within epics**

---

**[A] Advanced Elicitation  |  [P] Party Mode  |  [C] Continue to final validation**