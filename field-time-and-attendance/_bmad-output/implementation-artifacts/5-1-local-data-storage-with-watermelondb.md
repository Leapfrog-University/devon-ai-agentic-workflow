---
story_id: "5-1"
epic: "5"
title: "Local Data Storage with WatermelonDB"
status: "ready-for-dev"
points: 8
complexity: "very-high"
sprint: 1
---

# Story 5.1: Local Data Storage with WatermelonDB

## User Story
As a mobile app, I want to store all data locally using WatermelonDB, so foremen can work offline and sync when connected.

## Acceptance Criteria
- ✅ Initialize WatermelonDB with SQLite local storage
- ✅ Create tables: users, jobs, work_phases, crew_rosters, timecards, corrections, sync_queue
- ✅ Sync initial data from server on first login
- ✅ Data persisted locally
- ✅ Subsequent launches load from WatermelonDB (instant)
- ✅ Handles 50k+ records without lag
- ✅ Survives app crashes and restarts
- ✅ Cold app start loads data in <1 second
- ✅ Relationships properly configured
- ✅ Migrations support future schema changes

## Technical Details

### Database Setup
- Library: WatermelonDB (v0.26+)
- Backend: SQLite
- Schema: jobs, crews, timecards, corrections, sync_queue
- Relationships: job → phases, crew → timecards

### Initial Sync
- On login: fetch all jobs, phases, crews for tenant
- Store in WatermelonDB
- Mark as synced
- Ready for offline use

---

## Definition of Done
✅ WatermelonDB initialized
✅ Tables created
✅ Initial sync working
✅ Data persisting correctly
✅ Story 5-2 can start in Sprint 2

**Estimated Duration:** 6-8 hours
