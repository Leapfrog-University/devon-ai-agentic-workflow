---
story_id: "6-3"
epic: "6"
title: "Add Correction Notes and Explanation"
status: "ready-for-dev"
points: 1
complexity: "low"
sprint: 2
---

# Story 6.3: Add Correction Notes and Explanation

## User Story
As a foreman, I want to add a note explaining why I'm correcting an entry, so HR understands the reason and context.

## Acceptance Criteria
- ✅ Optional text field for correction notes
- ✅ Max 500 characters (reasonable explanation)
- ✅ Notes saved with correction
- ✅ Visible to HR in audit trail
- ✅ No notes required (optional)
- ✅ Correction saved with or without notes

## Technical Details

### Notes Field
- Text input, max 500 chars
- Optional (can submit empty)
- Stored with timecard_corrections

### Display
- HR dashboard shows notes alongside corrections
- Visible in correction history

---

## Definition of Done
✅ Notes field working
✅ HR can view notes
✅ Story 6-4 can start

**Estimated Duration:** 1 hour
