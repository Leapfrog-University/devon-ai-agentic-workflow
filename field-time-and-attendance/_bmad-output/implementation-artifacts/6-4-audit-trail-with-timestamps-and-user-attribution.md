---
story_id: "6-4"
epic: "6"
title: "Audit Trail with Timestamps and User Attribution"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 6.4: Audit Trail with Timestamps and User Attribution

## User Story
As the system, I want to record every correction with who made it, when, and what changed, so HR has complete visibility into data integrity.

## Acceptance Criteria
- ✅ Create audit log entry on every correction
- ✅ Log fields:
  - Timestamp (exact time)
  - User ID and name (who edited)
  - Original value (before)
  - New value (after)
  - Correction note (if provided)
  - Reason code (self-correction, past correction, HR override)
- ✅ Stored in separate timecard_corrections table (immutable)
- ✅ HR can view full audit trail per timecard
- ✅ Audit entries cannot be deleted/modified
- ✅ Queryable by date, user, timecard

## Technical Details

### Audit Table
```
timecard_corrections:
  id UUID PRIMARY KEY
  timecard_id UUID
  user_id UUID
  original_value DECIMAL
  new_value DECIMAL
  correction_note TEXT
  reason_code VARCHAR
  created_at TIMESTAMP
  updated_at TIMESTAMP
```

### Immutability
- Never update corrections (only insert)
- Soft delete if needed (deletedAt flag)
- Append-only log

---

## Definition of Done
✅ Audit logging working
✅ All corrections recorded
✅ Immutable storage
✅ Story 6-5 can start

**Estimated Duration:** 2-3 hours
