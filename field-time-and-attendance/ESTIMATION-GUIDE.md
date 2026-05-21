# FieldTime Sprint Estimation Guide

**Date:** 2026-05-13  
**Project:** field-time-and-attendance  
**Purpose:** Estimate all 58 stories for sprint planning

---

## Estimation Framework

### Story Points (Fibonacci Scale)

Use this to estimate complexity + effort:

| Points | Hours | Duration | Complexity | Examples |
|--------|-------|----------|-----------|----------|
| **1** | 1-2 | < 2 hours | Trivial | Update a label, fix typo, simple config |
| **2** | 2-4 | < half day | Simple | Single file change, small form field |
| **3** | 4-8 | 1 day | Moderate | Single feature, one component, basic integration |
| **5** | 8-16 | 1-2 days | Complex | Multi-component feature, API + DB + UI |
| **8** | 16-24 | 2-3 days | Very Complex | Whole workflow, major integration, significant testing |
| **13** | 24-32 | 3-5 days | Extremely Complex | Major system, heavy testing, multiple integrations |

### Estimation Tips

1. **Read acceptance criteria carefully** — scope is defined there
2. **Consider:** setup, coding, testing, integration, debugging
3. **Don't include:** waiting for others, code review, deployment
4. **Be realistic:** padding for unknowns is OK, but don't overestimate
5. **Compare within epic** — estimate relative to other stories
6. **High uncertainty = higher points** — if you're unsure, round up
7. **Team consensus** — if opinions differ >5 points, discuss first

---

## Epic 0: Project Setup & Infrastructure

**Context:** Initializing production-ready project with all tooling  
**Complexity:** High (many configurations, multiple services)  
**Uncertainty:** Medium (known tools, but multi-tech stack)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 0.1 | Initialize React Native with Obytes | None | Obytes template handles most setup, but TypeScript + routing + state mgmt config | ? |
| 0.2 | Initialize NestJS Backend | None | TypeORM + multi-tenancy foundation is complex, requires schema switching logic | ? |
| 0.3 | Set Up Docker Environment | 0.1, 0.2 | Docker Compose for 3 services (mobile, API, DB), hot-reload setup | ? |
| 0.4 | Configure CI/CD Pipeline | 0.1, 0.2 | GitHub Actions for lint, test, build for both frontend + backend | ? |

**Subtotal Points:** _____ / 4 stories

---

## Epic 1: User Authentication & Access Control

**Context:** Secure login system, session management, RBAC  
**Complexity:** High (security-sensitive, multiple integrations)  
**Uncertainty:** Medium (standard patterns, but mobile + backend coordination)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 1.1 | User Registration & Profile | Epic 0 done | Validation, hashing (bcrypt), email format, strength checks | ? |
| 1.2 | User Login | 1.1 | Email + password validation, token generation (access + refresh), redirect by role | ? |
| 1.3 | Session Timeout | 1.2 | 15-min inactivity timer, clear memory tokens, force re-auth | ? |
| 1.4 | User Logout | 1.2 | Clear tokens (memory + keychain), clear local state, redirect to login | ? |
| 1.5 | Role-Based Access Control | 1.2 | API guards per role, frontend UI filtering by role (foreman ≠ admin ≠ HR) | ? |
| 1.6 | Secure Token Storage | 1.2 | AccessToken in memory, RefreshToken in keychain, secure retrieval | ? |

**Subtotal Points:** _____ / 6 stories

---

## Epic 2: Multi-Tenant Data Isolation

**Context:** Database-level isolation (schema per tenant)  
**Complexity:** Very High (database architecture, concurrent request handling)  
**Uncertainty:** High (complex pattern, may need debugging)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 2.1 | Database Schema Creation | Epic 0 done | Create tenant schema (UUID), run migrations, register in tenant registry | ? |
| 2.2 | Multi-Tenant Request Routing | 2.1, Epic 1 done | TenantGuard validates user → tenant, sets TypeORM schema per request | ? |
| 2.3 | Cross-Tenant Access Prevention | 2.2 | API guards check tenant_id match, return 403 if mismatch, no data leak | ? |
| 2.4 | Audit Trail for Data Access | 2.2 | Log all API requests (user, tenant, endpoint, status), exclude sensitive data | ? |

**Subtotal Points:** _____ / 4 stories

---

## Epic 3: Admin Job & Crew Configuration

**Context:** Admin UI for jobs, phases, crew rosters, CSV import  
**Complexity:** Medium-High (CRUD operations, forms, file upload)  
**Uncertainty:** Low (straightforward CRUD patterns)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 3.1 | Admin Dashboard Layout | Epic 1 done | Dashboard with job list, stats, tabs (Jobs, Crews, Phases) | ? |
| 3.2 | Create New Job | 3.1 | Form input (name, location, date), auto-generate job code, validate, save | ? |
| 3.3 | Define Work Phases | 3.2 | Add phases per job, phase code auto-gen, soft delete, link to foreman UI | ? |
| 3.4 | Manage Crew Roster | 3.1 | Add/remove workers, assign to foreman, soft delete, UI visibility | ? |
| 3.5 | Import Crew from CSV | 3.4 | File upload, CSV parsing, validation, duplicate detection, bulk insert | ? |
| 3.6 | Update Config Anytime | 3.1-3.5 | No lock-out during foreman use, background sync, soft deletes preserve history | ? |

**Subtotal Points:** _____ / 6 stories

---

## Epic 4: Foreman Time Entry & Clock-In/Out (Core Value)

**Context:** Mobile UI for worker time entry, design system, matrix component  
**Complexity:** Medium-High (React Native, design tokens, responsive, haptics)  
**Uncertainty:** Medium (custom components, field-optimized UX)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 4.1 | Design System & Color Tokens | Epic 0 done | Create design tokens (colors, typography, spacing, WCAG AAA compliance) | ? |
| 4.2 | Time Entry Matrix Component | 4.1, Epic 3 done | Grid UI: workers (rows) × jobs (columns), render <2s, responsive, smooth scroll | ? |
| 4.3 | One-Tap Clock-In/Out | 4.2 | Tap cell → instant visual feedback, status change, checkmark, haptics, timestamp | ? |
| 4.4 | Edit Time Entry | 4.3 | Long-press/double-tap → edit dialog, change time, add note, save, sync | ? |
| 4.5 | Review & Submit Timecards | 4.3 | Summary screen, verify entries, flag anomalies, submit, confirmation | ? |
| 4.6 | Mobile-Optimized Layout | 4.2 | Responsive breakpoints: iPad landscape 2-col, iPhone portrait 1-col, no horizontal scroll | ? |

**Subtotal Points:** _____ / 6 stories

---

## Epic 5: Offline-First Sync

**Context:** Local data storage, background sync, conflict resolution  
**Complexity:** Very High (data consistency, background processes)  
**Uncertainty:** High (WatermelonDB learning curve, sync edge cases)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 5.1 | Local Data Storage (WatermelonDB) | Epic 4 done | Initialize DB, create tables, sync initial data from server, persist locally | ? |
| 5.2 | Background Sync (Last-Write-Wins) | 5.1 | Batch offline changes, send to `/api/sync`, server-side dedup, conflict resolution | ? |
| 5.3 | Offline Sync Queue & Retry | 5.2 | Queue failed syncs, auto-retry every 30s, exponential backoff, manual retry option | ? |
| 5.4 | Sync Status Indicators | 5.3 | Show ✓ (saved), ✓✓ (synced), ↕ (pending), update as sync progresses | ? |
| 5.5 | Offline Mode - Silent Sync | 5.1-5.4 | Identical UX online vs offline, no error dialogs, silent background sync, trust-building | ? |

**Subtotal Points:** _____ / 5 stories

---

## Epic 6: Timecard Corrections & Audit Trail

**Context:** Edit past entries, track corrections, HR visibility  
**Complexity:** Medium (CRUD + audit logging)  
**Uncertainty:** Low (straightforward audit pattern)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 6.1 | Edit Current Day Entries | Epic 4 done | Tap entry → edit dialog, change time/delete, save instantly, reflect in matrix | ? |
| 6.2 | Edit Past Entries | 6.1 | Calendar picker, select past date, edit matrix, add correction note, show flag | ? |
| 6.3 | Add Correction Notes | 6.2 | Optional text field (500 chars), explain why correction was made | ? |
| 6.4 | Audit Trail with Metadata | 6.2 | Create audit log entry (timestamp, user, before/after, note, reason code) | ? |
| 6.5 | HR Visibility to Corrections | 6.4 | HR dashboard shows correction history per timecard, collapsed/expandable, who/when/why | ? |

**Subtotal Points:** _____ / 5 stories

---

## Epic 7: HR Timecard Review & Approval

**Context:** HR dashboard, flagging, approval workflow, export  
**Complexity:** Medium (CRUD operations, reporting, export)  
**Uncertainty:** Low (standard dashboard patterns)

### Stories to Estimate

| Story | Title | Dependencies | Notes | Est. Points |
|-------|-------|--------------|-------|-------------|
| 7.1 | HR Dashboard with Filtering | Epic 6 done | Table: date, foreman, worker count, hours, status; filter tabs (All/Submitted/Flagged/Approved) | ? |
| 7.2 | Flag Timecards for Review | 7.1 | Button to flag, select reason (unusual hours, missing breaks, data quality), optional comment | ? |
| 7.3 | Foreman Responds to Flags | 7.2 | Foreman gets notification, views flag reason, responds with clarification, HR sees response | ? |
| 7.4 | Approve Individual Timecards | 7.1 | Click "Approve" button, update status, record timestamp + HR name, lock entry, log audit | ? |
| 7.5 | Batch Approve Timecards | 7.4 | Select multiple timecards, "Approve Selected" button, validation, batch update, 5s completion | ? |
| 7.6 | Export for Payroll | 7.4 | Date range picker, format (CSV/JSON), detail level (summary/full), download file, <10s completion | ? |

**Subtotal Points:** _____ / 6 stories

---

## Estimation Summary

Fill in your estimates above, then total by epic:

| Epic | Count | Subtotal Points | Avg Points/Story |
|------|-------|-----------------|------------------|
| Epic 0 | 4 | _____ | _____ |
| Epic 1 | 6 | _____ | _____ |
| Epic 2 | 4 | _____ | _____ |
| Epic 3 | 6 | _____ | _____ |
| Epic 4 | 6 | _____ | _____ |
| Epic 5 | 5 | _____ | _____ |
| Epic 6 | 5 | _____ | _____ |
| Epic 7 | 6 | _____ | _____ |
| **TOTAL** | **58** | **_____** | **_____** |

---

## Team Capacity Questions

Once estimation is done, answer these for sprint planning:

1. **Team Size:** How many developers? ________
2. **Availability:** Full-time or part-time? ________
3. **Sprint Length:** 2 weeks? 1 week? ________
4. **Velocity Target:** How many points per sprint? (Total points / # of sprints)
5. **Blockers:** Any vacations, meetings, other commitments in next 3 months?

---

## Next Steps After Estimation

1. ✅ Fill in estimates above (30-60 min meeting)
2. 📧 Share this doc with me with all estimates filled in
3. 🚀 I'll run sprint planning with your capacity data
4. 📊 Get back: Sprint allocation, velocity projections, risk flags

---

## Tips for Estimation Session

- **Time box it:** 45-60 minutes max (don't overthink)
- **Use Planning Poker:** Have team members guess independently, discuss outliers
- **Relative sizing:** Estimate 4.3 (clock-in) first as reference, then estimate others relative to it
- **Highlight uncertainties:** If estimate is >8 points, flag for potential breakdown
- **Assume happy path:** Don't add 50% buffer for "what ifs" — that's what retrospectives fix
- **Document assumptions:** Note any assumptions about tech/tools that might change

Good luck! Let me know when you have estimates ready. 🎯
