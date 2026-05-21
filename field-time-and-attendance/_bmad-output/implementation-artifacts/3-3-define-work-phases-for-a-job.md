---
story_id: "3-3"
epic: "3"
title: "Define Work Phases for a Job"
status: "ready-for-dev"
points: 2
complexity: "medium"
sprint: 1
---

# Story 3.3: Define Work Phases for a Job

## User Story
As a site admin, I want to define work phases for a job, so foremen can track time by phase when clocking workers in.

## Acceptance Criteria
- ✅ Click "Add Phase" on job detail page
- ✅ Enter Phase Name: Foundation, Framing, Electrical, etc.
- ✅ Phase Code optional (auto-generated if blank)
- ✅ Validates phase name not empty
- ✅ Creates phase linked to job
- ✅ Immediately visible in phase list
- ✅ Can add multiple phases in sequence
- ✅ Can delete phase (only if no timecards reference)
- ✅ Phases appear as columns in foreman matrix
- ✅ Idempotent (creating same phase twice is safe)

## Technical Details

### Phase Data
- id, jobId, name, code, createdAt

### Code Generation
- Pattern: <2-digit job phase sequence>
- Example: F01, F02, F03

---

## Definition of Done
✅ Phase creation working
✅ Visible in UI
✅ Story 3-4 can start

**Estimated Duration:** 1.5-2 hours
