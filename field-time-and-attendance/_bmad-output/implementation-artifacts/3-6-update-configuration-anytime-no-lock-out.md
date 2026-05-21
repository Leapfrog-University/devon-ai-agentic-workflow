---
story_id: "3-6"
epic: "3"
title: "Update Configuration Anytime (No Lock-Out)"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 1
---

# Story 3.6: Update Configuration Anytime (No Lock-Out)

## User Story
As a site admin, I want to add/remove jobs, phases, and workers at any time without affecting foremen's time entry, so the job site can adapt to changing crews and schedules.

## Acceptance Criteria
- ✅ Foreman continues time entry without interruption
- ✅ Foreman receives updated job/phase list within 10 seconds
- ✅ No entries lost
- ✅ No confirmation dialogs block foreman work
- ✅ Config changes propagated via background sync
- ✅ Deletions are soft (preserve historical data)
- ✅ No database locks prevent concurrent updates
- ✅ Admin and foreman operations don't block each other

## Technical Details

### Implementation
- Background sync: polling for config changes
- Soft deletes: timestamp-based (deletedAt)
- No database locks: optimistic locking
- Message queue: optional for scale

### Sync Strategy
- Client polls every 10s for config changes
- Version-based: last_updated timestamp
- Only fetch if version changed

---

## Definition of Done
✅ No lock-outs occur
✅ Config updates work
✅ Background sync functional
✅ Epic 3 complete

**Estimated Duration:** 4-5 hours
