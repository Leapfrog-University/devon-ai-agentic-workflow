---
story_id: "4-5"
epic: "4"
title: "Review and Submit Timecards"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 4.5: Review and Submit Timecards

## User Story
As a foreman, I want to see a summary of all clocked workers before submitting, so I can verify everything is correct before sending to HR.

## Acceptance Criteria
- ✅ Click "Review and Submit" button
- ✅ Summary screen shows:
  - List of all clocked workers with clock times
  - Total hours per worker per job
  - Any anomalies (e.g., >12 hours in a day, warnings)
  - "Submit" and "Back to Edit" buttons
- ✅ Summary highlights unusual entries (overnight shifts)
- ✅ Foreman can click any entry to edit it
- ✅ Click "Submit" locks timecards
- ✅ Shows confirmation: "✓ Timecards submitted for X workers. Data syncing to HR..."
- ✅ No entries lost
- ✅ Redirect to home screen

## Technical Details

### Summary Logic
- Aggregate all timecard entries for the day
- Calculate total hours per worker
- Detect anomalies: >12 hrs, unusual patterns
- Highlight for user review

### Submit Action
- Validate all entries present
- Mark timecard as "submitted" (locked)
- Queue for sync
- Show success message

### Permissions
- Foreman can only submit own timecards
- HR can override submission if needed

---

## Definition of Done
✅ Review screen working
✅ Anomalies highlighted
✅ Submit functional
✅ Confirmation shown
✅ Epic 4 Sprint 1 complete

**Estimated Duration:** 2-3 hours
