---
story_id: "3-4"
epic: "3"
title: "Manage Crew Roster (Add/Remove Workers)"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 3.4: Manage Crew Roster (Add/Remove Workers)

## User Story
As a site admin, I want to add workers to the crew roster and assign them to foremen, so foremen see the correct crew when clocking in.

## Acceptance Criteria
- ✅ View current crew members
- ✅ Show: name, foreman assignment, status
- ✅ Click "Add Worker" button
- ✅ Enter: worker name, assigned foreman, role (optional)
- ✅ Worker added immediately
- ✅ Appears in foreman's crew list
- ✅ Can remove worker (soft delete, preserves history)
- ✅ Can reassign worker to different foreman
- ✅ Roster visible to assigned foremen (read-only)
- ✅ Changes take effect within 2 seconds

## Technical Details

### Crew Data
- id, jobId, name, foremanId, role, tenantId, deletedAt (soft delete)

### Permissions
- Admin: full CRUD
- Foreman: read-only view of assigned crew

---

## Definition of Done
✅ Crew roster management working
✅ Story 3-5 can start

**Estimated Duration:** 2-3 hours
