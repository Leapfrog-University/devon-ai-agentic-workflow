---
story_id: "6-2"
epic: "6"
title: "Edit Past Timecard Entries (Retroactive Corrections)"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 6.2: Edit Past Timecard Entries (Retroactive Corrections)

## User Story
As a foreman, I want to correct an entry from yesterday or earlier, so I can fix errors not caught before submission.

## Acceptance Criteria
- ✅ Click "Edit Past" on home screen
- ✅ Select a date (calendar picker)
- ✅ View entries for that day in matrix format
- ✅ Tap any entry to edit (same as current day)
- ✅ Add correction note: "Javier was available, correcting..."
- ✅ On save:
  - Show confirmation: "Changes Javier's total for Monday from 0 to 8"
  - Update entry
  - Mark with flag: "Edited by Marcus on Tue 2:35 PM"
  - HR sees in audit trail
- ✅ Foreman can only edit own entries
- ✅ HR can edit any entry

## Technical Details

### Calendar Picker
- Date selection UI
- Show entries for selected date
- Edit same as current day

### Correction Flag
- timestamp: when edited
- editor: userId
- original_value, new_value
- Stored in timecard_corrections table

---

## Definition of Done
✅ Past date editing working
✅ Correction notes saved
✅ Flags visible to HR
✅ Story 6-3 can start

**Estimated Duration:** 2-3 hours
