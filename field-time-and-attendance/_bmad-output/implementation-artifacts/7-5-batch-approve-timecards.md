---
story_id: "7-5"
epic: "7"
title: "Batch Approve Timecards"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 7.5: Batch Approve Timecards

## User Story
As an HR manager, I want to approve multiple timecards at once, so I can process a week's worth efficiently.

## Acceptance Criteria
- ✅ HR dashboard: check boxes for timecards
- ✅ Or "Select All" button
- ✅ Click "Approve Selected" button
- ✅ System validates all selected:
  - No flagged entries (unless confirmed)
  - No anomalies that require individual review
- ✅ If validation passes: approves all in one action
- ✅ If validation fails: shows specific errors
  - "3 timecards are flagged, approve anyway?"
- ✅ All approved timecards marked
- ✅ Confirmation dialog before submitting
- ✅ Batch approval completes in <5 seconds for 50-100 timecards

## Technical Details

### Batch Logic
- Collect selected timecard IDs
- Validate each
- Execute bulk update if all valid
- Return count: "Approved 45 timecards"

### Validation
- Check for flags
- Optional: check for anomalies

### Performance
- Use batch insert/update
- Transaction-based for consistency

---

## Definition of Done
✅ Batch approval working
✅ Validation functional
✅ Performance acceptable
✅ Story 7-6 can start

**Estimated Duration:** 2-3 hours
