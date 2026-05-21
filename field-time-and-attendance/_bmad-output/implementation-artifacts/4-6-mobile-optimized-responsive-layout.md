---
story_id: "4-6"
epic: "4"
title: "Mobile-Optimized Responsive Layout"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 4.6: Mobile-Optimized Responsive Layout

## User Story
As a foreman using iPad or iPhone, I want the time entry matrix to adapt to each screen size, so the interface works well on both shared iPad and personal phones.

## Acceptance Criteria
- ✅ iPad landscape (≥600px): 2-column layout (crew list + job matrix)
- ✅ iPhone portrait (<600px): 1-column layout (crew list stacked, swipeable job tabs)
- ✅ Touch targets remain ≥48pt on both devices
- ✅ Text readable (16pt minimum for labels)
- ✅ No horizontal scrolling required on iPhone
- ✅ Layout switches smoothly on device rotate
- ✅ All content visible without zooming
- ✅ Tested on actual devices (iPad + iPhone)

## Technical Details

### Breakpoints
- Mobile: <600px (portrait orientation)
- Tablet: ≥600px (landscape orientation)

### Layout Switching
- useWindowDimensions hook
- Conditional rendering by breakpoint
- Smooth transitions on rotation

### Touch Targets
- Minimum 48pt × 48pt (Apple HIG standard)
- Extra padding on mobile for gloved hands

---

## Definition of Done
✅ Responsive working
✅ Device rotation handled
✅ Tested on physical devices
✅ Epic 4 complete

**Estimated Duration:** 2-3 hours
