# Task: As a developer, I want unit tests for user service APIs so that I can ensure reliability and prevent regressions

**Trello Card:** https://trello.com/c/Gq96tTnm/1-as-a-developer-i-want-unit-tests-for-user-service-apis-so-that-i-can-ensure-reliability-and-prevent-regressions

## Goal
## Description

Add unit tests for all user service API endpoints in Go to ensure correctness, proper error handling, and prevent regressions. Tests should isolate handlers by mocking dependencies and validating HTTP behavior.

---

## Scope

Cover the following endpoints:

- **GET /api/v1/users/:id** – Retrieve a user by ID
- **POST /api/v1/users** – Create or upsert a user profile
- **GET /api/v1/users** – Retrieve all users
- **DELETE /api/v1/users/:id** – Delete a user by ID

---

## Test Scenarios

### GET /api/v1/users/:id

- Returns `200 OK` with user data for valid ID
- Returns `404 Not Found` if user does not exist
- Returns `400 Bad Request` for invalid ID (if applicable)

### POST /api/v1/users

- Returns `201 Created` for new user
- Returns `200 OK` (or appropriate code) for upsert
- Returns `400 Bad Request` for invalid payload
- Handles malformed JSON body

### GET /api/v1/users

- Returns `200 OK` with user list
- Returns empty list when no users exist

### DELETE /api/v1/users/:id

- Returns `204 No Content` on successful deletion
- Returns `404 Not Found` if user does not exist
- Returns `400 Bad Request` for invalid ID

---

## Technical Requirements (Go-specific)

- Use Go’s built-in `testing` package
- Use `net/http/httptest` to simulate HTTP requests/responses
- Mock dependencies via interfaces (e.g., repository/service layer)
- Avoid real database or external service calls
- Use table-driven tests where applicable

---

## Acceptance Criteria

- Unit tests exist for all endpoints and major scenarios
- Tests validate:
  - HTTP status codes
  - Response body (JSON structure & fields)
- All tests pass locally and in CI
- Code coverage meets agreed threshold (e.g., ≥ 80%)
- Tests are readable and follow Go conventions

---

## Optional (Nice-to-have)

- Use libraries like:
  - `testify` (assertions & mocks)
- Validate JSON responses using struct comparison
- Include edge cases (empty body, large payloads)

## Acceptance Criteria
- [ ] Unit tests exist for all endpoints and major scenarios
- [ ] Tests validate:

HTTP status codes

Response body (JSON structure & fields)
- [ ] All tests pass locally and in CI
- [ ] Code coverage meets agreed threshold (e.g., ≥ 80%)
- [ ] Tests are readable and follow Go conventions

## Notes
- Assigned to: Nadeeshan Devon
- Labels: , P1
- Due date: 2026-05-08T10:00:00.000Z
