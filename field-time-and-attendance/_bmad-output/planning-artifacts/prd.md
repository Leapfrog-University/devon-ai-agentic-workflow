---
stepsCompleted: ["step-01-init", "step-01b-continue", "step-02-discovery", "step-02b-vision", "step-02c-executive-summary", "step-03-success", "step-04-journeys", "step-05-domain", "step-06-innovation", "step-07-project-type", "step-08-scoping", "step-09-functional", "step-10-nonfunctional", "step-11-polish"]
releaseMode: 'phased'
inputDocuments: 
  - "technical-react-native-nestjs-offline-first-multi-tenant-research-2026-05-07.md"
workflowType: 'prd'
project_name: 'field-time-and-attendance'
user_name: 'Nadeeshandevon'
date: '2026-05-07'
classification:
  projectType: 'mobile_saas'
  domain: 'construction_field_operations'
  complexity: 'low_to_medium'
  projectContext: 'greenfield'
  mvpScope:
    multiTenant: true
    coreFeatures: 'clock_in_out_job_tracking'
    authentication: 'device_agnostic_user_credentials'
    integrations: 'none_standalone'
    compliance: 'general_standards'
    keyConstraints: 'field_first_design_offline_capable_employee_level_multi_job'
---

# Product Requirements Document: Field-Time-and-Attendance

**Author:** Nadeeshandevon  
**Date:** 2026-05-07  
**Project:** field-time-and-attendance  
**Type:** Mobile SaaS - Time & Attendance Tracking for Ground-Level Workers

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Success Criteria](#success-criteria)
3. [Product Scope](#product-scope)
4. [User Journeys](#user-journeys)
5. [Project Scoping & Phased Development](#project-scoping--phased-development)
6. [Mobile App Specific Requirements](#mobile-app-specific-requirements)
7. [Functional Requirements](#functional-requirements)
8. [Non-Functional Requirements](#non-functional-requirements)

---

## Executive Summary

FieldTime is a field-first mobile SaaS application that digitizes time tracking for construction foremen and their crews, replacing manual spreadsheet-based time entry with a structured, error-reducing digital workflow. The product solves an immediate, costly operational problem: construction site foremen spend significant time manually entering worker timecards into spreadsheets at day's end, introducing delays, transcription errors, and administrative overhead that cascades into payroll processing delays and reconciliation headaches.

FieldTime enables foremen to record worker time in real-time or at day's end through a mobile-optimized interface (iPad/smartphone), eliminating manual data entry, reducing errors, and accelerating payroll readiness. Multi-tenant architecture supports independent workspaces for different construction companies while maintaining data isolation and compliance.

### What Makes This Special

**Strategic Positioning:** FieldTime serves two customer segments simultaneously:
1. **Existing SaaS Customers** — The company's marketing, branding, and training software customer base has explicit requirements to reduce manual time-tracking costs. FieldTime becomes a land-and-expand product, increasing revenue per customer while deepening platform adoption.
2. **New Customer Segment** — Construction companies seeking to digitize time tracking gain a field-first alternative to office-centric solutions.

**Field-First Design:** Unlike office-designed time tracking tools, FieldTime is optimized for construction job sites: outdoor use, offline capability (field workers can operate without connectivity), large touch targets, high-contrast visuals, and iPad landscape orientation. This design bridges the gap between field operations and administrative systems.

**Future Integration Pathway:** The MVP establishes the data foundation for downstream integrations—particularly payroll system connectivity—enabling deeper automation and revenue expansion without rearchitecting the core product.

### Project Classification

| Attribute | Value |
|---|---|
| **Project Type** | Mobile SaaS (iOS/Android/iPad) |
| **Domain** | Construction / Field Operations |
| **Complexity** | Low-to-Medium |
| **Context** | Greenfield product (new build, existing company) |
| **Multi-Tenancy** | Yes (independent workspaces per customer) |

---

## Success Criteria

### User Success

**Speed:** Foremen can record timecards for a typical crew (10 foremen managing 20 workers each) within 5 minutes, reducing end-of-day administrative overhead compared to manual spreadsheet entry.

**Error Reduction:** Target 99% data accuracy on first entry. Offline scenarios may require manual correction workflows; clients acknowledge and accept this risk as a tradeoff for field-first capability. Fallback solutions for enhanced offline support are deferred to post-MVP phases.

**Reliability:** Technical incidents and their impact on data integrity are jointly assessed with clients before launch. Risk mitigation strategies are documented and agreed upon; users understand the current reliability posture and acceptable failure modes.

### Business Success

**Customer Adoption:** 10-50 existing SaaS customers successfully deploy FieldTime within 12 months of launch, demonstrating product-market fit among the company's current user base.

**New Logos:** MVP focuses exclusively on existing customer adoption (land-and-expand strategy). New customer acquisition is evaluated post-launch based on retention and satisfaction metrics.

**Revenue Impact:** MVP phase prioritizes product-market fit and customer success over revenue targets. Revenue forecasting occurs post-MVP validation; success is measured by customer satisfaction, adoption rate, and churn prevention rather than MRR/ARR.

**Churn Prevention:** FieldTime successfully reduces customer churn by addressing time-tracking pain points for existing SaaS customers, increasing platform stickiness and customer lifetime value.

### Technical Success

**Data Integrity:** Multi-tenant data isolation is rock-solid with zero tolerance for cross-tenant data leakage or inconsistency. Schema-based tenant separation (per research) prevents data bleed across customer workspaces.

**Offline Capability:** MVP supports brief connectivity loss (intermittent field network disruptions) with automatic sync on connectivity restoration. Extended offline workflows (full days without connectivity) are deferred to post-MVP; users operate primarily online with graceful handling of temporary disruptions.

**Performance:** Application performance meets general mobile app guidelines for iOS/Android: fast launch (<2s), responsive UI interactions (<100ms), and reliable background sync without significant battery drain.

---

## Product Scope

### MVP - Minimum Viable Product

**Core Features:**
- **Clock-in/Clock-out:** Foremen record worker time entry per job and phase code
- **Job Tracking:** Link time entries to specific jobs and work phases
- **Multi-Tenant Isolation:** Independent workspaces for different construction companies
- **User Authentication:** Device-agnostic login with user credentials (supports both shared-device and personal-device workflows)
- **Offline-Lite:** Works online; handles brief connectivity loss with sync-on-reconnect

**Out of Scope for MVP:**
- Equipment hours tracking
- Production quantity tracking
- Cost reporting
- Payroll system integrations
- Push notifications
- Device features (camera, GPS, biometric)
- Android support
- Extended offline workflows (multi-day field operations)

### Growth Features (Post-MVP)

- Equipment hours tracking against jobs
- Production quantity tracking per work phase
- Cost reporting and dashboards
- Payroll system integrations (ADP, Gusto, Rippling, etc.)
- Enhanced offline capability (multi-day field operations without connectivity)
- Role-based access control (RBAC) for site managers

### Vision (Future)

- Real-time team collaboration features (live updates of who's on-site)
- Predictive analytics for crew scheduling
- Mobile-native compliance tracking (prevailing wage verification, union labor requirements)
- AI-assisted timecard validation and anomaly detection

---

## User Journeys

### Journey 1: Foreman's Daily Time Entry (Success Path)

**Persona:** Marcus, 15-year foreman managing a 12-person crew

**Situation:** It's 4:45 PM on a Wednesday. Marcus has overseen his crew on a commercial construction site all day—two jobs running in parallel. His crew worked across different job codes, took lunch, and switched between projects twice. Historically, Marcus would spend 45 minutes filling out paper timecards or wrestling with a spreadsheet. Today is different.

**The Journey:**

1. **Opening:** Marcus pulls out the iPad left at the job trailer. He sees a simple matrix: crew members down the left, today's jobs across the top.
2. **First entry:** He taps "Jose" + "North Tower (Job A)" and enters 8 hours. The app saves immediately.
3. **Switching jobs:** Mid-day his crew moved to the South lot. Marcus enters times for workers who switched: 4 hours on Job A, 4 hours on Job B.
4. **End of day:** In 6 minutes, Marcus has recorded time for all 12 crew members across 2 jobs. No transcription errors. The data is structured and accurate.
5. **Sync moment:** He steps into the office. The iPad syncs the timecards to the server. A checkmark appears: "Timecards submitted for approval."
6. **Relief:** Marcus doesn't think about timecards again. HR will handle validation and payroll processing.

**Requirements Revealed:** Simple matrix-style time entry UI; fast data entry (<6 minutes); offline-capable with sync on connectivity; clear submission confirmation.

### Journey 2: Foreman's Error Recovery (Edge Case)

**Persona:** Marcus, correcting a timecard entry

**Situation:** It's Tuesday morning. Marcus is filling in timecards for Monday (he was in meetings and couldn't enter them live). He realizes one crew member, Javier, actually worked Monday, not Tuesday, because he was returning from a day off. Marcus needs to correct the entry.

**The Journey:**

1. **Problem:** Marcus taps "Javier" + "Monday" and sees 0 hours.
2. **Correction:** He adds 8 hours to Monday for Job A.
3. **Confirmation:** The app shows "This changes Javier's total for Monday from 0 to 8. OK?" Marcus confirms.
4. **Timestamp:** The system records when and by whom the correction was made (audit trail for HR).
5. **Context note:** Marcus adds a note: "Javier requested day off Tuesday, correcting to Monday"—visible to HR for clarity.
6. **Submitted:** Corrected data is ready for HR review and approval.

**Requirements Revealed:** Edit/correction capability for past entries; audit timestamps; optional context notes; confirmation dialogs; risk acceptance framework for offline scenarios.

### Journey 3: Site Admin Setup (Admin User)

**Persona:** Kelly, Site Manager/Admin

**Situation:** Kelly is onboarding a new job site into FieldTime. She needs to create the job, define work phases, assign foremen, and configure worker rosters.

**The Journey:**

1. **Admin Login:** Kelly logs in with site-admin credentials and sees a dashboard with active jobs, teams, and worker management.
2. **New Job:** She clicks "Add Job" and fills in: Job name (North Towers Commercial), location, start date. System auto-generates job code (NT-2026-05-COMM).
3. **Work Phases:** She defines phases: Foundation (F01), Framing (F02), Electrical (E01). These become columns in the foreman's time entry matrix.
4. **Assign Foremen:** She selects which foremen (Marcus, others) are assigned to this job.
5. **Import Workers:** She uploads the crew roster: worker names, assigned foreman, role. System knows Jose reports to Marcus.
6. **Go Live:** In 10 minutes, the job is configured. Foremen see it on their devices and can start tracking time.
7. **Ongoing Management:** As workers join or foremen change, Kelly updates the roster without disrupting active timecards.

**Requirements Revealed:** Admin dashboard for job/phase setup; foreman assignment management; worker roster import/manual entry; simple configuration workflow (<10 minutes per job).

### Journey 4: HR/Payroll Admin Review (Operations User)

**Persona:** Patricia, HR Manager

**Situation:** Patricia reviews submitted timecards to validate accuracy before payroll processing. She flags data quality issues, communicates with foremen for clarification, and approves batches.

**The Journey:**

1. **HR Dashboard:** Patricia logs in and sees all submitted timecards for the week with status (submitted, flagged, approved).
2. **Quick scan:** Marcus's data looks clean and consistent.
3. **Flag anomaly:** One foreman submitted 18 hours for a single worker in one day. Patricia flags this entry.
4. **Communication:** System notifies the foreman: "Worker X entry (18 hrs) needs review. Can you confirm?" Foreman responds: "Confirmed—Emergency repairs, overtime authorized."
5. **Approve flagged entry:** Patricia reviews the clarification and approves the entry.
6. **Batch approval:** She approves all remaining timecards for the week.
7. **Data export:** She exports clean timecard data (future: direct payroll system integration).
8. **Payroll ready:** Timecards flow cleanly from field to HR to payroll with no manual re-entry.

**Requirements Revealed:** Timecard review/report dashboard; flagging and approval workflow; two-way communication; audit trails; data export capability.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-Solving MVP — Solve the immediate pain point (replace manual spreadsheet time entry) for a single beta customer, validate product-market fit and user experience in field conditions, and gather feedback before scaling.

**MVP Team & Timeline:** 3-4 full-stack iOS developers + backend/infra support. Estimated **4-6 month timeline** to MVP launch.

**Launch Strategy:** Beta launch with one existing SaaS customer; this customer becomes the reference case for expanding to 10-50 customers post-MVP.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
1. Foreman's daily time entry (clock-in/clock-out for crew across multiple jobs)
2. Site admin job and crew configuration
3. HR/Payroll admin timecard review and approval

**Must-Have MVP Capabilities:**
- **Time Entry Matrix UI:** Fast, touch-optimized iPad/iPhone interface; 10 foremen × 20 workers × 2 jobs in <6 minutes
- **Multi-Tenant Isolation:** Schema-based tenant separation; zero data leakage between customers
- **Offline-Lite Sync:** Works online; gracefully handles brief connectivity loss with local caching and auto-sync
- **User Authentication:** Device-agnostic login with credentials (supports shared iPad and personal devices)
- **Data Integrity:** 99% first-entry accuracy; timestamps on all entries/corrections; audit trails for compliance
- **Admin Configuration:** Job creation, work phase definition, crew roster management (<10 min per job setup)
- **HR Review & Approval:** Timecard review dashboard, flagging/approval workflow, two-way communication for clarifications
- **iOS App Store Readiness:** Privacy policy, standard app permissions, compliance with App Store guidelines

### Post-MVP Growth & Vision

**Phase 2 (Growth - Post-MVP):**
- Equipment hours tracking against jobs
- Production quantity tracking per work phase
- Cost reporting and dashboards
- Role-based access control (RBAC) for multi-role site teams
- Enhanced offline capability (multi-day field operations)
- Android platform support

**Phase 3 (Vision - Future):**
- Payroll system integrations (ADP, Gusto, Rippling)
- Real-time team collaboration features
- Predictive analytics for crew scheduling
- Mobile-native compliance tracking (prevailing wage, union labor)
- AI-assisted timecard validation and anomaly detection

### Risk Mitigation Strategy

**Technical Risks:**
- **Data Integrity/Multi-Tenancy:** Highest risk. *Mitigation:* Extensive integration testing with schema isolation before beta; one customer's data cannot leak to others.
- **Offline Sync Complexity:** Medium risk. *Mitigation:* MVP uses offline-lite (works online, handles brief loss). Full offline deferred to Phase 2.
- **iOS App Performance:** Low risk. *Mitigation:* React Native is proven; focus on optimized UI/UX for outdoor use (large touch targets, high contrast).

**Market Risks:**
- **Product-Market Fit:** Will beta customer adopt and use FieldTime regularly? *Mitigation:* Beta customer is existing SaaS user with stated pain (manual spreadsheet entry); high likelihood of adoption. Gather usage metrics and feedback weekly.
- **Adoption Speed:** Will other customers adopt after MVP? *Mitigation:* Success criteria is 10-50 customers in 12 months; Phase 2 features (equipment, cost reporting) drive expansion.

**Resource Risks:**
- **Small Team Scope Creep:** Can 3-4 developers deliver MVP without expanding scope? *Mitigation:* Strict MVP definition (no Growth features in Phase 1). Weekly scope review. If scope pressure emerges, defer to Phase 2 explicitly.
- **Infrastructure/DevOps Needs:** Can team manage multi-tenant deployment, monitoring, backups? *Mitigation:* Leverage managed cloud services (AWS RDS, CloudWatch) to minimize ops burden. One team member owns infrastructure.

### Success Metrics for MVP

- **Technical:** Zero data leakage in multi-tenant tests; 99% data accuracy on entries; <2s app launch time
- **User:** Beta customer actively using app for daily time entry; <6 minutes to record crew timecards
- **Business:** Beta customer retention (no churn); positive feedback on field UX; ready to onboard 2-3 additional customers post-MVP

---

## Mobile App Specific Requirements

### Platform Requirements

**MVP Platform:** iOS only, supporting iPhone and iPad.
- Minimum iOS version: iOS 14+ (aligns with React Native compatibility and App Store requirements)
- Device orientation: iPad landscape primary (foremen use shared iPad on job site); iPhone portrait secondary (foremen with personal devices)
- iPad optimization: Large touch targets (minimum 44x44pt for outdoor use), high-contrast UI for glare visibility, simplified navigation for field conditions

**Future Phases:** Android support (separate development timeline post-MVP validation)

### Device Permissions

**Required MVP permissions:**
- None beyond standard app sandbox permissions
- No camera, location, contacts, or biometric access required for MVP
- Future phases: GPS location tagging and barcode scanning (if validated as value-adds)

### Offline Mode

**MVP Offline Capability:** Offline-lite with graceful degradation
- Works reliably when connected (primary assumption)
- Handles brief connectivity loss: entries saved locally, auto-sync when connectivity restored
- Data integrity: No loss of entries during temporary disconnection; sync conflict resolution uses last-write-wins with timestamps
- Does NOT support multi-day offline workflows (full days without connectivity deferred to growth phase)

### Push Notifications Strategy

**MVP:** Not included. Notifications deferred to post-MVP phases.

**Future consideration:** In-app notifications (banners) and push notifications for critical events (timecard validation flagged, approval workflow updates).

### App Store Compliance

**Standard iOS App Store requirements:**
- Privacy policy (data handling and user privacy practices)
- Standard app permissions disclosure
- Compliance with Apple's App Store Review Guidelines (section 4.3 on time-tracking apps if applicable)
- No special compliance requirements beyond standard SaaS practices

---

## Functional Requirements

### User Management & Authentication

- FR1: Foreman can log in with email and password
- FR2: Multiple users can access the same device with different login credentials
- FR3: Users can log out and return to login screen
- FR4: Foreman's login session persists across app backgrounding and return (until explicit logout)
- FR5: Site admin can log in with credentials and see admin-only dashboard
- FR6: HR admin can log in with credentials and see timecard review dashboard
- FR7: The system enforces role-based access (foreman sees time entry; admin sees configuration; HR sees approval)

### Timecard Data Entry

- FR8: Foreman can view matrix interface: crew members (rows) × jobs (columns) for current day
- FR9: Foreman can enter hours for a crew member on a specific job by tapping cell and entering value
- FR10: Foreman can enter time for multiple crew members across multiple jobs in sequence
- FR11: Foreman can review all entries for the current day before submission
- FR12: Foreman can submit completed timecards when all entries are done
- FR13: Foreman can see visual confirmation that timecards were submitted successfully
- FR14: System records timestamp of when each timecard entry was submitted

### Timecard Correction & Audit Trail

- FR15: Foreman can edit timecard entries for the current day
- FR16: Foreman can edit timecard entries for previous days (for retroactive corrections)
- FR17: When editing an entry, system shows current value and asks for confirmation
- FR18: Foreman can add a text note to explain correction reason (optional)
- FR19: System records timestamp and foreman ID for every correction
- FR20: HR can view complete audit trail of all corrections (who, when, what changed, reason note)

### Admin Configuration & Job Setup

- FR21: Site admin can create a new job (define job name, location, start date)
- FR22: System auto-generates unique job code for each job
- FR23: Site admin can define work phases for a job (e.g., Foundation, Framing, Electrical)
- FR24: Site admin can assign foremen to jobs (specify which foremen lead which jobs)
- FR25: Site admin can manage crew roster: add/remove workers and assign to foremen
- FR26: Site admin can import crew roster from file (CSV or similar) or enter manually
- FR27: Site admin can update job and crew configuration at any time (no lock-out)

### Offline Capability & Data Sync

- FR28: When device is offline, foreman can still enter and save timecard data locally
- FR29: When device regains connectivity, app automatically syncs saved local timecards to server
- FR30: System prevents loss of offline entries during sync (all local data preserved)
- FR31: If same entry is changed on device and server simultaneously, last-write-wins with server timestamp
- FR32: Foreman sees visual indicator when sync is in progress or failed
- FR33: Foreman can retry failed syncs manually

### Multi-Tenancy & Data Isolation

- FR34: Each construction company's data is isolated in separate database schema
- FR35: Foreman logging into Company A cannot access Company B's timecards or crew data
- FR36: System prevents cross-tenant data queries (zero possibility of Company A seeing Company B's data)

### Timecard Review & Approval Workflow

- FR37: HR admin can view all submitted timecards in a report/dashboard view
- FR38: HR admin can see timecard status: submitted, flagged, approved
- FR39: HR admin can flag a timecard as requiring review (e.g., unusual hours, data quality issue)
- FR40: When HR flags an entry, system notifies the originating foreman
- FR41: Foreman receives notification and can view the flagged entry and reason
- FR42: Foreman can respond with clarification or correction note
- FR43: HR admin can approve individual timecards or batch-approve multiple timecards
- FR44: Approved timecards show approval status and timestamp
- FR45: HR admin can export approved timecards in structured data format (ready for payroll integration in future)

---

## Non-Functional Requirements

### Performance

- NFR1: Time entry matrix renders within 2 seconds of app launch
- NFR2: Entering a single timecard cell (tap, input, save) completes within 1 second on device with WiFi
- NFR3: Submitting a full day of timecards (12 workers × 2 jobs) completes within 10 seconds
- NFR4: Admin job creation and crew roster import completes within 5 minutes for typical site
- NFR5: HR dashboard loads timecard list and review interface within 3 seconds
- NFR6: Offline entries save to local device storage instantly (no network wait)

### Security & Data Protection

- NFR7: All data in transit between app and server is encrypted (TLS 1.2+)
- NFR8: All sensitive data at rest on server is encrypted (AES-256 or equivalent)
- NFR9: Passwords are hashed and salted using industry-standard algorithm (bcrypt, scrypt, or Argon2)
- NFR10: API authentication uses secure token-based authentication (JWT or OAuth 2.0)
- NFR11: Cross-tenant data access is prevented: Foreman from Company A cannot query Company B data, even with valid session
- NFR12: Database schema isolation enforces tenant boundaries at SQL query level
- NFR13: User sessions time out after 15 minutes of inactivity for security
- NFR14: Admin and HR interfaces require re-authentication before sensitive actions (data export, approvals)
- NFR15: All API endpoints validate that requesting user has permission for requested tenant and data

### Data Integrity & Reliability

- NFR16: Zero data loss during sync: all offline-entered timecards successfully sync to server, even if sync interrupted
- NFR17: Offline entries persist locally and can be retried if sync fails; user has manual retry option
- NFR18: Sync conflict resolution uses server-side timestamp (last-write-wins); no duplicate or lost entries
- NFR19: Database transactions ensure atomic writes: timecard entries are either fully written or fully rolled back (no partial saves)
- NFR20: Backup strategy: automated daily backups to secure cloud storage, retained for 30 days

### Data Privacy & Compliance

- NFR21: Employee names, wage/hour data, and crew assignments are treated as sensitive PII
- NFR22: User privacy policy documents data collection, usage, and retention practices
- NFR23: Users can request their data be deleted (right to deletion where applicable)
- NFR24: GDPR compliance: system logs data access and supports audit trails if requested
- NFR25: No employee data is shared with third parties without explicit consent (outside organization boundaries)
- NFR26: App logs do not contain sensitive employee or wage data; logs are retained for 30 days for debugging

---