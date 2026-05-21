---
story_id: "7-3"
epic: "7"
title: "Foreman Responds to Flagged Entries"
status: "ready-for-dev"
points: 3
complexity: "medium"
sprint: 2
---

# Story 7.3: Foreman Responds to Flagged Entries

## User Story
As a foreman, I want to respond to HR's flag with clarification, so HR understands my data is correct.

## Acceptance Criteria
- ✅ Foreman receives flag notification
- ✅ Opens notification → view flagged entry details
- ✅ View HR's flagging reason and comment
- ✅ Click "Respond" button
- ✅ Type response: "Confirmed—Emergency repairs, overtime authorized"
- ✅ Send response
- ✅ Response appears in HR dashboard next to flag
- ✅ HR notified of response (in-app)
- ✅ Foreman can provide evidence/clarification
- ✅ Response stored in audit trail

## Technical Details

### Response Data
- flag_id, foreman_id, response_text, created_at

### Notifications
- HR receives: "Marcus responded to your flag on timecard X"
- In-app notification

### Audit Trail
- All flag/response interactions logged

---

## Definition of Done
✅ Foreman can respond
✅ HR sees response
✅ Audit trail recorded
✅ Story 7-4 can start

**Estimated Duration:** 2-3 hours
