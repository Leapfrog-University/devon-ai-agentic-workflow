---
story_id: "4-2"
epic: "4"
title: "Create Time Entry Matrix Component"
status: "ready-for-dev"
points: 8
complexity: "high"
sprint: 1
---

# Story 4.2: Create Time Entry Matrix Component

## User Story
As a foreman, I want to see a matrix interface with crew members and jobs, so I can quickly clock workers in and out.

## Acceptance Criteria
- ✅ Left column: Worker names (auto-populated from crew roster)
- ✅ Top row: Job names/phases (auto-populated from job config)
- ✅ Cells: Status indicators (clocked in = green dot, clocked out = gray)
- ✅ Matrix renders within 2 seconds
- ✅ Responsive: iPad landscape 2 jobs × 20 workers, mobile portrait 1 job × 10 workers
- ✅ Smooth scroll, 60 FPS
- ✅ Only shows assigned workers
- ✅ Tap-to-interact (no long-press)
- ✅ Visual feedback on tap
- ✅ No horizontal scroll on mobile

## Technical Details

### Component Structure
```
TimeEntryMatrix
├── WorkerColumn
│   └── WorkerCell (tappable)
├── JobRow
│   └── JobCell (header)
└── MatrixGrid
    └── TimeEntryCell (status indicator)
```

### Performance
- Virtualization for large lists
- Memoization for cells
- Lazy loading crew data

---

## Definition of Done
✅ Matrix rendering correctly
✅ Performance acceptable
✅ Responsive working
✅ Stories 4-3 and 4-4 can start

**Estimated Duration:** 6-8 hours
