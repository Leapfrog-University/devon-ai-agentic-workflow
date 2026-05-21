---
story_id: "7-4"
epic: "7"
title: "Approve Individual Timecards"
status: "ready-for-dev"
points: 2
complexity: "medium"
sprint: 2
---

# Story 7.4: Approve Individual Timecards

## User Story
As an HR manager, I want to approve individual timecards after reviewing them, so the timecard data is finalized and ready for payroll.

## Acceptance Criteria
- ✅ HR viewing timecard in detail
- ✅ Click "Approve" button
- ✅ System updates:
  - Status to "Approved"
  - Records approval timestamp and HR admin name
  - Removes "Flagged" status (if previously flagged)
  - Timecard moves to "Approved" tab
- ✅ Timecard locked (no further edits without HR override)
- ✅ Approved status visible to foreman (timecard history)
- ✅ Approval logged in audit trail
- ✅ Confirmation message shown

## Technical Details

### Approval Data
- timecard_id, approved_by, approved_at, status='approved'

### Lock
- Add approved_at timestamp
- Block future edits unless admin override

### Visibility
- Foreman sees "Approved" badge in timecard history

---

## Definition of Done
✅ Approval working
✅ Status updated
✅ Audit trail recorded
✅ Story 7-5 can start

**Estimated Duration:** 1.5-2 hours
