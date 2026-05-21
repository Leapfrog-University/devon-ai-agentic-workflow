---
story_id: "2-3"
epic: "2"
title: "Cross-Tenant Access Prevention via API Guards"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 1
---

# Story 2.3: Cross-Tenant Access Prevention via API Guards

## User Story
As the system, I want API endpoints to validate tenant ownership before returning data, so even with a compromised token, another company's data cannot be accessed.

## Acceptance Criteria
- ✅ Compare JWT tenant_id with resource tenant_id
- ✅ Mismatch returns 403 Forbidden
- ✅ No data returned on failed check
- ✅ No error reveals resource exists
- ✅ Applied to all protected endpoints
- ✅ Catches timecards access attempts
- ✅ Catches jobs access attempts
- ✅ Catches crews access attempts
- ✅ Catches HR reports access attempts
- ✅ Unit tested with multiple tenants

## Technical Details

### Guard Logic
1. Extract resource tenant_id from request
2. Compare with JWT tenant_id
3. Allow only if equal
4. Return 403 if mismatch

### Defense In Depth
- Schema switching (primary)
- API guards (secondary)
- Query validation (tertiary)

---

## Definition of Done
✅ Guards functional
✅ Attempts blocked with 403
✅ No data leakage
✅ Tests comprehensive

**Estimated Duration:** 3-4 hours
