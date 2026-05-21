---
story_id: "7-1"
epic: "7"
title: "HR Dashboard with Timecard List and Status Filtering"
status: "ready-for-dev"
points: 5
complexity: "medium"
sprint: 2
---

# Story 7.1: HR Dashboard with Timecard List and Status Filtering

## User Story
As an HR manager, I want to see all submitted timecards with status, so I can manage the approval workflow efficiently.

## Acceptance Criteria
- ✅ HR dashboard displays:
  - Table: Date, Foreman, Worker Count, Total Hours, Status, Actions
  - Filter tabs: All | Submitted | Flagged | Approved
  - Quick stats: X submitted, Y flagged, Z approved this week
  - "Approve All" bulk action button
- ✅ Dashboard loads within 3 seconds
- ✅ Updates automatically when foremen submit (real-time)
- ✅ Click row to see detailed breakdown
- ✅ Sort by date, foreman, status
- ✅ Search by foreman name

## Technical Details

### Table Data
- timecards with: id, date, foreman, workerCount, totalHours, status, createdAt

### Statuses
- submitted: initial state
- flagged: HR flagged for review
- approved: HR approved, ready for payroll

### Real-time Updates
- WebSocket or polling every 5s
- Auto-refresh table on new timecards

---

## Definition of Done
✅ Dashboard loading correctly
✅ Filtering working
✅ Real-time updates functional
✅ Story 7-2 can start

**Estimated Duration:** 3-4 hours
