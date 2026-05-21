---
story_id: "5-5"
epic: "5"
title: "Offline Mode - Silent, Invisible Sync"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 2
---

# Story 5.5: Offline Mode - Silent, Invisible Sync

## User Story
As a foreman working offline, I want the app to work exactly as if I'm online, so I don't think about connectivity and just work.

## Acceptance Criteria
- ✅ App accepts input immediately (no "offline" warning)
- ✅ Shows same visual feedback (checkmark, green dot)
- ✅ Works identically to online mode (same speed, same UI)
- ✅ No error dialogs, no warnings, no "offline" badge
- ✅ Later when connectivity returns:
  - Sync happens silently in background
  - Foreman sees entries update to ✓✓ without action
  - No sync confirmation dialog
  - Data appears on other devices (HR dashboard)
- ✅ Offline experience indistinguishable from online
- ✅ Trust is built through invisible reliability

## Technical Details

### Network Detection
- Monitor connectivity with react-native-netinfo
- Don't show connectivity status to user
- Queue changes locally regardless of connectivity
- Attempt sync whenever online

### UX Strategy
- Never say "offline"
- Never require user action for sync
- Let sync happen silently
- Only show success (✓✓)
- Hide technical details

### Testing
- Disable wifi, clock workers in
- Verify entries saved locally
- Re-enable wifi, verify entries sync
- Check HR dashboard sees data

---

## Definition of Done
✅ Offline mode seamless
✅ No offline messaging
✅ Sync happens silently
✅ Epic 5 complete

**Estimated Duration:** 3-4 hours
