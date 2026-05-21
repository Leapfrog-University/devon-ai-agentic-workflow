---
story_id: "3-5"
epic: "3"
title: "Import Crew Roster from CSV"
status: "ready-for-dev"
points: 5
complexity: "medium-high"
sprint: 1
---

# Story 3.5: Import Crew Roster from CSV

## User Story
As a site admin, I want to upload a CSV file with crew member data, so I can bulk-add workers instead of entering them one by one.

## Acceptance Criteria
- ✅ Click "Import CSV" on crew page
- ✅ Select file with columns: worker_name, foreman_name, role
- ✅ Validates CSV format and required columns
- ✅ Checks for existing workers (prevents duplicates)
- ✅ Matches foreman names to actual foremen
- ✅ Imports valid rows (skips duplicates with warning)
- ✅ Shows: "Imported 2 of 2 workers"
- ✅ Imports in <5 seconds for 50-100 workers
- ✅ Foreman names case-insensitive
- ✅ Invalid rows show specific error messages

## Technical Details

### CSV Format
```
worker_name,foreman_name,role
Jose Garcia,Marcus Smith,Laborer
Maria Lopez,Marcus Smith,Carpenter
```

### Validation
- Required columns: worker_name, foreman_name
- Foreman must exist
- Duplicate detection: worker_name + foremanId

---

## Definition of Done
✅ CSV import working
✅ Validation robust
✅ Story 3-6 can start

**Estimated Duration:** 4-5 hours
