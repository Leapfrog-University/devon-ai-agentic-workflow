---
story_id: "5-3"
epic: "5"
title: "Offline Sync Queue and Retry Mechanism"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 2
---

# Story 5.3: Offline Sync Queue and Retry Mechanism

## User Story
As a foreman, I want failed syncs to automatically retry, so I don't have to manually re-send data if the network drops.

## Acceptance Criteria
- ✅ Sync attempt fails (no connectivity or server error)
- ✅ System marks sync as pending
- ✅ Auto-retries every 30 seconds
- ✅ Subtle retry indicator shown (icon, not intrusive)
- ✅ No error dialog or notification
- ✅ Continues retrying until successful
- ✅ Foreman can manually trigger retry
- ✅ Once synced, indicator updates to ✓ (synced)
- ✅ All entries get updated timestamp
- ✅ Exponential backoff: 30s → 60s → 120s (max 5 min)

## Technical Details

### Retry Strategy
- Initial: 30s
- Backoff: ×2 each attempt (max 5 min)
- Max retries: unlimited until success
- Manual retry: bypass backoff, try immediately

### Storage
- Pending syncs: stored in WatermelonDB queue
- Persist across app restarts
- Removed only when synced successfully

### UX
- Subtle icon: ↕ (sync in progress)
- No "syncing..." modal
- No notifications
- Silent background process

---

## Definition of Done
✅ Retry mechanism working
✅ Exponential backoff implemented
✅ Manual retry functional
✅ Story 5-4 can start

**Estimated Duration:** 3-4 hours
