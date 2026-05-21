---
story_id: "2-4"
epic: "2"
title: "Audit Trail for Multi-Tenant Data Access"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 2.4: Audit Trail for Multi-Tenant Data Access

## User Story
As a security auditor, I want to log all data access across tenants, so unauthorized access attempts can be detected and investigated.

## Acceptance Criteria
- ✅ Logs timestamp, method, endpoint
- ✅ Logs user ID, tenant ID, role
- ✅ Logs response status code
- ✅ Logs errors and access denials
- ✅ Logs stored separately from app data
- ✅ Includes failed access attempts
- ✅ 30-day retention
- ✅ No sensitive data logged
- ✅ Queryable by tenant

## Technical Details

### Audit Table
```
audit_logs (public schema):
  id UUID PRIMARY KEY
  tenant_id UUID
  user_id UUID
  method VARCHAR
  endpoint VARCHAR
  status_code INTEGER
  error_message TEXT
  created_at TIMESTAMP
```

### What NOT to Log
- Passwords, tokens, API keys
- Wage data, PII details
- Request/response bodies

---

## Definition of Done
✅ Audit logging working
✅ All relevant events logged
✅ No sensitive data
✅ Queryable and retained

**Estimated Duration:** 2-3 hours
