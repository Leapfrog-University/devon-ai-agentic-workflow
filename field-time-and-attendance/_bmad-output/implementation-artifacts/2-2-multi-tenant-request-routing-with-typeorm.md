---
story_id: "2-2"
epic: "2"
title: "Multi-Tenant Request Routing with TypeORM"
status: "ready-for-dev"
points: 8
complexity: "very-high"
sprint: 1
---

# Story 2.2: Multi-Tenant Request Routing with TypeORM

## User Story
As a backend service, I want TypeORM to automatically switch to the correct tenant schema for each request, so all queries run against the authenticated user's tenant data.

## Acceptance Criteria
- ✅ Request contains JWT with tenant_id
- ✅ TenantGuard validates user belongs to tenant_id
- ✅ Guard calls connection.setSchema(tenant_id)
- ✅ All queries execute against tenant schema
- ✅ Schema switch is request-scoped
- ✅ Schema resets after request
- ✅ Invalid tenant_id returns 403
- ✅ No queries on public schema (except migrations)
- ✅ Concurrent requests use correct schemas

## Technical Details

### TenantGuard Implementation
1. Extract tenant_id from JWT
2. Validate user has access
3. Set TypeORM schema
4. Execute request handlers
5. Reset schema in finally block

### TypeORM Configuration
- Dynamic schema: connection.setSchema()
- Per-request isolation
- Connection pool: shared, schema per request

---

## Definition of Done
✅ TenantGuard working
✅ Schema switching functional
✅ No cross-tenant data visible
✅ Stories 2-3 and 2-4 can start

**Estimated Duration:** 6-8 hours
