---
story_id: "6-5"
epic: "6"
title: "HR Visibility into Correction History"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 6.5: HR Visibility into Correction History

## User Story
As an HR manager, I want to see the complete correction history for any timecard, so I understand what was changed and why before approving.

## Acceptance Criteria
- ✅ HR dashboard: click timecard to view details
- ✅ If corrections exist, show:
  - Original submitted entry
  - All corrections (timestamp, user, reason note)
  - Current final state
  - Count of corrections made
- ✅ Correction history collapsed by default (expandable)
- ✅ Show who made each change (foreman or admin)
- ✅ Helps assess data quality and patterns
- ✅ Clear indication of modification chain

## Technical Details

### UI Components
- OriginalEntryCard: shows submitted values
- CorrectionHistoryList: expandable timeline
  - Each correction shows: timestamp, user, change, note
- CurrentStateCard: final values

### Data Loading
- Fetch timecard with corrections joined
- Sort by timestamp DESC
- Lazy-load full correction notes

---

## Definition of Done
✅ HR can view correction history
✅ Timeline clear and readable
✅ All corrections visible
✅ Epic 6 complete

**Estimated Duration:** 2-3 hours
