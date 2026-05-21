---
story_id: "1-1"
epic: "1"
title: "User Registration and Profile Storage"
status: "ready-for-dev"
points: 5
complexity: "high"
sprint: 1
---

# Story 1.1: User Registration and Profile Storage

## User Story
As a site admin or foreman, I want to register a new user account with email and password, so I can access FieldTime with my own credentials.

## Acceptance Criteria
- ✅ Sign up form with email, password, full name
- ✅ Email format validation
- ✅ Password: min 12 chars, mixed case, numbers
- ✅ Duplicate email check
- ✅ Password hashed with bcrypt
- ✅ User role defaults to "foreman"
- ✅ Account creation timestamp recorded
- ✅ User assigned to tenant
- ✅ Confirmation email sent (Phase 2)
- ✅ Redirect to login with success message

## Technical Details

### API Endpoint
- POST /auth/register
- Body: { email, password, fullName }
- Response: { userId, message }

### Database
- users table: id, email, fullName, passwordHash, role, tenantId, createdAt

### Security
- Password: bcrypt with salt (cost factor: 10+)
- Validation: frontend + backend
- Error message: generic "Registration failed"

---

## Deliverables
1. Auth module with registration controller
2. User entity and repository
3. Registration validation schema (Zod/class-validator)
4. Password hashing service
5. API endpoint POST /auth/register
6. Tests for validation and security

---

## Definition of Done
✅ Registration endpoint working  
✅ Password securely hashed  
✅ Tests passing  
✅ Story 1-2 can start

**Estimated Duration:** 4-5 hours
