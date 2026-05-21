---
story_id: "1-3"
epic: "1"
title: "Session Timeout and Forced Re-Authentication"
status: "ready-for-dev"
points: 2
complexity: "medium"
sprint: 1
---

# Story 1.3: Session Timeout and Forced Re-Authentication

## User Story
As a security-conscious user, I want inactive sessions to timeout automatically, so my account is protected if I leave my device unattended.

## Acceptance Criteria
- ✅ 15-minute inactivity timeout
- ✅ Clears AccessToken from memory
- ✅ Redirects to login screen
- ✅ Shows "Session expired" message
- ✅ RefreshToken still valid within 7 days
- ✅ No user data exposed
- ✅ Backend validates token expiration

## Technical Details

### Implementation
- Client: useEffect with inactivity listener
- Timeout: 15 minutes
- Reset on: touch, swipe, navigation
- Backend: verify token expiration on each request

---

## Definition of Done
✅ Inactivity timeout working
✅ Session cleared correctly
✅ Redirect functional
✅ No data leakage

**Estimated Duration:** 2-3 hours
