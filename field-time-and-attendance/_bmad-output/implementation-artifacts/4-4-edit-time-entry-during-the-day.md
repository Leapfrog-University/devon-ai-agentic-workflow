---
story_id: "4-4"
epic: "4"
title: "Edit Time Entry During the Day"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 4.4: Edit Time Entry During the Day

## User Story
As a foreman, I want to edit or correct a time entry for a worker, so I can fix mistakes without re-entering all workers.

## Acceptance Criteria
- ✅ Long-press or double-tap cell to edit
- ✅ Edit dialog shows current time entry
- ✅ Option to change time or clock out
- ✅ Option to add note (optional)
- ✅ Confirm/Cancel buttons
- ✅ Edit completes in <1 second
- ✅ Change saved immediately
- ✅ Change syncs offline
- ✅ No lost entries
- ✅ Matrix updates instantly

## Technical Details

### Edit Dialog
- Time picker: time-only input
- Note field: optional text
- Buttons: Confirm, Cancel, Delete

### Persistence
- Save to local state immediately
- Queue for sync if offline
- Update UI instantly

---

## Definition of Done
✅ Edit dialog functional
✅ Changes persistent
✅ Epic 4 Sprint 1 portion complete

**Estimated Duration:** 2-3 hours
