---
story_id: "5-4"
epic: "5"
title: "Sync Status Indicators (✓ Saved, ✓✓ Synced)"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 5.4: Sync Status Indicators (✓ Saved, ✓✓ Synced)

## User Story
As a foreman, I want to see clear visual indicators of what's saved locally vs synced to the server, so I trust my data is safe.

## Acceptance Criteria
- ✅ Tap worker cell to clock in
- ✅ Immediately: shows ✓ (saved locally)
- ✅ Online: updates to ✓✓ (synced to server) within 2-5s
- ✅ Offline: shows ↕ (pending sync) until online
- ✅ No user action required
- ✅ Indicator is small and non-intrusive
- ✅ Color changes: gray → orange/green based on status
- ✅ Updates automatically as sync progresses
- ✅ No "syncing..." loading screen

## Technical Details

### Status States
- ✓ = saved locally (WatermelonDB)
- ✓✓ = synced to server (backend confirmed)
- ↕ = pending sync (offline, waiting for connectivity)

### Visual Design
- Icon only (checkmarks, arrows)
- Color coding: orange (pending), green (synced)
- Size: 12-16px (subtle)
- Position: cell corner or next to timestamp

### Implementation
- useEffect monitors sync status
- RxDB observable subscribes to sync queue
- Auto-update UI when status changes

---

## Definition of Done
✅ Indicators displaying correctly
✅ Updates in real-time
✅ Story 5-5 can start

**Estimated Duration:** 2-3 hours
