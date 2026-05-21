---
story_id: "6-1"
epic: "6"
title: "Edit Timecard Entries for Current Day"
status: "ready-for-dev"
points: 2
complexity: "medium"
sprint: 2
---

# Story 6.1: Edit Timecard Entries for Current Day

## User Story
As a foreman, I want to correct a time entry I made today before submitting, so I can fix typos or mistakes without starting over.

## Acceptance Criteria
- ✅ Tap cell with existing entry to edit
- ✅ Edit dialog shows: worker, job, time
- ✅ Option to change time or clock out
- ✅ "Confirm" and "Cancel" buttons
- ✅ Update time
- ✅ Delete entry (clock out)
- ✅ Cancel change
- ✅ Within same day (no flag)
- ✅ Edit saved immediately
- ✅ Matrix reflects change instantly

## Technical Details

### Edit Dialog
- Show current time entry
- Time picker for new time
- Confirm/Cancel buttons
- No notes required (same day)

### Storage
- Save immediately to WatermelonDB
- Update UI instantly
- Queue for sync if offline

---

## Definition of Done
✅ Edit dialog working
✅ Changes saving
✅ Story 6-2 can start

**Estimated Duration:** 2 hours
