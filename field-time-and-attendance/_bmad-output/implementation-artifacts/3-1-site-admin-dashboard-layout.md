---
story_id: "3-1"
epic: "3"
title: "Site Admin Dashboard Layout"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 1
---

# Story 3.1: Site Admin Dashboard Layout

## User Story
As a site admin, I want to see a dashboard with all jobs, phases, and crews for my company, so I can manage everything from one place.

## Acceptance Criteria
- ✅ Dashboard displays list of all jobs
- ✅ Shows job name, location, start date, status
- ✅ Quick stats: Total jobs, active crews, total workers
- ✅ Navigation tabs: Jobs | Crews | Phases
- ✅ "Add Job" button (prominent)
- ✅ Dashboard loads within 3 seconds
- ✅ Data filtered by tenant only
- ✅ Layout responsive (tablet/desktop optimized)

## Technical Details

### Components
- JobsList: table with job data
- StatsCard: shows summary numbers
- Navigation tabs for Jobs/Crews/Phases
- AddJobButton: primary action

### Data
- jobs table: id, name, location, startDate, status, tenantId

---

## Definition of Done
✅ Dashboard rendering
✅ Data loading correctly
✅ No cross-tenant data visible
✅ Stories 3-2 through 3-6 can start

**Estimated Duration:** 2-3 hours
