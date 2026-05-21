---
story_id: "4-3"
epic: "4"
title: "One-Tap Clock-In/Clock-Out with Visual Feedback"
status: "ready-for-dev"
points: 5
complexity: "medium"
sprint: 1
---

# Story 4.3: One-Tap Clock-In/Clock-Out with Visual Feedback

## User Story
As a foreman, I want to tap a worker's name to clock them in, so time entry is fast and intuitive.

## Acceptance Criteria
- ✅ Tap worker cell to clock in
- ✅ Worker status: gray (out) → green (in) instantly
- ✅ Shows checkmark icon (✓) for 1 second
- ✅ Records timestamp
- ✅ Shows label: "Clocked in 2:35 PM"
- ✅ Visual response <100ms
- ✅ Haptic feedback: subtle vibration
- ✅ Tap again to clock out (green → gray)
- ✅ Offline-queues if no connectivity
- ✅ No confirmation dialog
- ✅ Robust error handling

## Technical Details

### State Changes
- Initial: gray, no timestamp
- Clocked in: green, timestamp, checkmark
- Clocked out: gray, latest timestamp

### Haptics
- Library: react-native-haptic-feedback
- Pattern: light vibration pulse
- Timing: 50ms

---

## Definition of Done
✅ Tap-to-clock working
✅ Visual feedback smooth
✅ Haptics triggering
✅ Story 4-4 can start

**Estimated Duration:** 4-5 hours
