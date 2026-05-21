---
story_id: "2-1"
epic: "2"
title: "Database Schema Creation per Tenant"
status: "ready-for-dev"
points: 8
complexity: "very-high"
sprint: 1
---

# Story 2.1: Database Schema Creation per Tenant

## User Story
As a deployment system, I want each tenant to have its own isolated database schema, so Company A's data is completely separated from Company B's at the database level.

## Acceptance Criteria
- ✅ Creates PostgreSQL schema named tenant_<uuid>
- ✅ Runs migrations to create all tables in tenant schema
- ✅ Creates: users, jobs, work_phases, crew_rosters, timecards, corrections, approvals, audit_logs
- ✅ Verifies schema created successfully
- ✅ Registers schema mapping in tenant registry
- ✅ No tables in public schema (metadata only)
- ✅ Schema completely isolated
- ✅ Idempotent (safe to retry)

## Technical Details

### Schema Structure
- public schema: tenant_registry table only
- tenant_<uuid> schema: all application tables

### Tenant Registry Table
```
tenant_registry (public schema):
  id UUID PRIMARY KEY
  company_name VARCHAR
  schema_name VARCHAR UNIQUE
  created_at TIMESTAMP
```

### Deliverables
1. Migration script for schema creation
2. Tenant registry table
3. CLI command to provision tenant
4. Idempotency checks
5. Tests for schema isolation

---

## Definition of Done
✅ Schema creation working
✅ Migrations running on new schema
✅ Tenant registry functional
✅ Story 2-2 can start

**Estimated Duration:** 6-8 hours
