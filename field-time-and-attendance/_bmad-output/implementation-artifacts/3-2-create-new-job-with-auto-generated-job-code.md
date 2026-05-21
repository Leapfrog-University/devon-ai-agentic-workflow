---
story_id: "3-2"
epic: "3"
title: "Create New Job with Auto-Generated Job Code"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 3.2: Create New Job with Auto-Generated Job Code

## User Story
As a site admin, I want to create a new job by entering basic info, so the system automatically generates a unique job code.

## Acceptance Criteria
- ✅ Form: Job Name, Location, Start Date
- ✅ Validates all fields filled
- ✅ Auto-generates job code: <location>-<YYYY-MM>-<type>
- ✅ Example: DT-2026-06-COMM
- ✅ Code guaranteed unique within tenant
- ✅ Creates job in database
- ✅ Status defaults to "Active"
- ✅ Redirects to job detail page
- ✅ Shows success message
- ✅ Creation completes in <1 second

## Technical Details

### Job Code Generation
- Location shorthand: first 2 chars
- Format: <location>-<YYYY-MM>-<type>
- Type: COMM (commercial), RES (residential), IND (industrial)
- Uniqueness: query check before insert

---

## Definition of Done
✅ Job creation working
✅ Code auto-generated correctly
✅ Story 3-3 can start

**Estimated Duration:** 2-3 hours
