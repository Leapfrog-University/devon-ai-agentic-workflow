---
story_id: "7-2"
epic: "7"
title: "Flag Timecards for Review"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 7.2: Flag Timecards for Review

## User Story
As an HR manager, I want to flag anomalies, so I can review unusual entries before approving.

## Acceptance Criteria
- ✅ Click timecard to view details
- ✅ Click "Flag for Review" button
- ✅ Select reason from dropdown:
  - Unusual hours (>12 hrs in a day)
  - Missing breaks
  - Data quality issue
  - Other
- ✅ Add optional comment: "Verify this 18-hour entry with Marcus"
- ✅ Timecard marked as "Flagged" (yellow status)
- ✅ Notification sent to originating foreman (in-app)
- ✅ Foreman receives flag with HR's comment
- ✅ Flag appears in HR dashboard

## Technical Details

### Flag Data
- timecard_id, reason, comment, flagged_by, flagged_at

### Notifications
- In-app: notification center
- Future: email notifications (Phase 2)

### Status
- Timecard moves to "Flagged" tab

---

## Definition of Done
✅ Flagging working
✅ Foreman notified
✅ Story 7-3 can start

**Estimated Duration:** 2-3 hours
