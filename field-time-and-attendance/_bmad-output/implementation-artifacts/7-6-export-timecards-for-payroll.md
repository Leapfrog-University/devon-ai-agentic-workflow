---
story_id: "7-6"
epic: "7"
title: "Export Timecards for Payroll"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 7.6: Export Timecards for Payroll

## User Story
As an HR manager, I want to export approved timecards in a payroll-ready format, so I can send data to the payroll system.

## Acceptance Criteria
- ✅ Click "Export" button on dashboard
- ✅ Prompted to select:
  - Date range (week, month, custom date picker)
  - Export format: CSV or JSON
  - Detail level: Summary (total/worker) or Detail (hour-by-hour)
- ✅ On "Export":
  - File generated with structure:
    ```
    Date, Foreman, Worker, Job, Phase, Hours, HourlyRate, TotalCost
    2026-05-10, Marcus, Jose Garcia, North Tower, Foundation, 8, [blank], [blank]
    ```
  - File downloaded to device
  - Can email or upload to payroll system
- ✅ Privacy-safe (no passwords, tokens)
- ✅ File is read-only (formulas in Excel)
- ✅ Exports in <10 seconds for typical month

## Technical Details

### Export Formats
- CSV: comma-separated, Excel-compatible
- JSON: structured data format

### File Structure
```csv
Date,Foreman,Worker,Job,Phase,Hours,Rate,Cost
2026-05-10,Marcus Smith,Jose Garcia,North Tower,Foundation,8.0,,
```

### Generation
- Query: approved timecards for date range
- Transform: format for payroll
- Download: trigger browser download

---

## Definition of Done
✅ Export working
✅ Formats correct
✅ File downloads successfully
✅ Epic 7 complete
✅ Sprint 2 complete!

**Estimated Duration:** 2-3 hours
