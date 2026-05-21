---
story_id: "5-2"
epic: "5"
title: "Background Sync with Last-Write-Wins Conflict Resolution"
status: "ready-for-dev"
points: 8
complexity: "very-high"
sprint: 2
---

# Story 5.2: Background Sync with Last-Write-Wins Conflict Resolution

## User Story
As a backend service, I want to handle offline sync from mobile devices, so all offline entries are safely merged with server data.

## Acceptance Criteria
- ✅ Foreman enters 10+ timecards offline
- ✅ Device regains connectivity
- ✅ System batches all local changes
- ✅ Sends batch to /api/sync endpoint
- ✅ Includes: user_id, timestamp, changes
- ✅ Server processes each change:
  - If entry doesn't exist: create it
  - If entry exists: use server timestamp (newer wins)
  - If deleted locally: mark deleted (soft delete/tombstone)
- ✅ All offline entries synced within 10 seconds
- ✅ No data lost during sync
- ✅ Handles partial failures gracefully (retry)
- ✅ Idempotent (safe to retry without duplicating)

## Technical Details

### Sync Endpoint
- POST /api/sync
- Body: { userId, tenantId, changes: [...] }
- Response: { synced: count, conflicts: [...] }

### Conflict Resolution
- Compare timestamps: server_timestamp vs local_timestamp
- Last-write-wins: newer timestamp takes precedence
- Server timestamp is source of truth

### Implementation
- Outbox pattern: all changes stored durably before sending
- Batch processing: group changes, send as transaction
- Deduplication: prevent duplicate entries on retry

---

## Definition of Done
✅ Sync endpoint working
✅ Conflict resolution functional
✅ No data loss
✅ Story 5-3 can start

**Estimated Duration:** 6-8 hours
