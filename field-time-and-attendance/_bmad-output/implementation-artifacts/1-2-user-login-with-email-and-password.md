---
story_id: "1-2"
epic: "1"
title: "User Login with Email and Password"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 1
---

# Story 1.2: User Login with Email and Password

## User Story
As a foreman, site admin, or HR manager, I want to log in with my email and password, so I can access my FieldTime account.

## Acceptance Criteria
- ✅ Login form with email and password
- ✅ Email format validation
- ✅ User existence check
- ✅ Password verification against hash
- ✅ Generic error message for invalid credentials
- ✅ Issues AccessToken (15-min expiration, memory)
- ✅ Issues RefreshToken (7-day expiration, keychain)
- ✅ Returns user role and tenant_id
- ✅ Redirects to role-appropriate dashboard
- ✅ Session persists on app backgrounding
- ✅ No sensitive data in token payload

## Technical Details

### API Endpoint
- POST /auth/login
- Body: { email, password }
- Response: { accessToken, refreshToken, user: { id, role, tenantId } }

### Tokens
- AccessToken: JWT, 15 min TTL, stored in memory (React Context)
- RefreshToken: JWT, 7 days TTL, stored in secure keychain

### Security
- Password verification: bcrypt.compare()
- Error: "Invalid email or password" (prevent user enumeration)
- No plaintext passwords logged

---

## Definition of Done
✅ Login endpoint working
✅ Tokens issued correctly
✅ Role-based redirect working
✅ Stories 1-3 through 1-6 can start

**Estimated Duration:** 4-5 hours
