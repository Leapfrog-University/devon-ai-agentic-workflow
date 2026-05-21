---
story_id: "1-5"
epic: "1"
title: "Role-Based Access Control (RBAC)"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 1
---

# Story 1.5: Role-Based Access Control (RBAC)

## User Story
As a system, I want to enforce role-based access to different features, so foremen, admins, and HR managers see only features relevant to their role.

## Acceptance Criteria
- ✅ Three roles: foreman, site_admin, hr_admin
- ✅ Foreman: time entry, offline sync, corrections
- ✅ Site Admin: job/phase creation, crew roster
- ✅ HR Admin: timecard review, flagging, approval
- ✅ Foreman cannot access admin endpoints (403)
- ✅ Admin cannot access HR endpoints (403)
- ✅ HR cannot access foreman endpoints (403)
- ✅ Role embedded in JWT token
- ✅ Validated on every protected request
- ✅ Frontend UI filtered by role

## Technical Details

### Guards
- RoleGuard: validates role on protected endpoints
- Public endpoints: /auth/login, /auth/register
- Protected endpoints: check user.role

### Frontend Routing
- expo-router: conditionally render screens by role
- Navigation: hide tabs based on role

---

## Definition of Done
✅ Guards working
✅ API returns 403 for unauthorized roles
✅ Frontend UI filtered correctly
✅ Tests covering all 3 roles

**Estimated Duration:** 4-5 hours
