# Plan: Unit Tests for User Service APIs

## Target file tree

```
user-service/
├── internal/
│   ├── db/
│   │   ├── db.go                    (modified: add Querier interface)
│   │   └── querier_mock.go          (new: mock implementation for tests)
│   └── handlers/
│       ├── user.go                  (modified: accept Querier interface instead of pgxpool.Pool)
│       └── user_test.go             (new: comprehensive unit tests)
```

## Step-by-step implementation

### Step 1: Create Querier interface (db/db.go)
Add a `Querier` interface to `internal/db/db.go` that abstracts the database operations needed by the handlers. The interface should include:
- `QueryRow(ctx, query, args) → Row`  (or equivalent that returns a scanned row)
- `Query(ctx, query, args) → Rows` (or equivalent that returns rows)
- `Exec(ctx, query, args) → error`

The interface will allow the handler to accept a mock implementation in tests without requiring a real database connection.

**File**: `user-service/internal/db/db.go`

### Step 2: Create mock Querier (db/querier_mock.go)
Create a mock implementation of the Querier interface using `testify/mock` or Go's `testing` package. The mock should:
- Track method calls and their arguments
- Return configurable responses (success, not-found, error states)
- Support table-driven test scenarios

Alternatively, implement a simple manual mock struct that implements the Querier interface without external dependencies.

**File**: `user-service/internal/db/querier_mock.go`

### Step 3: Update handlers to use Querier interface (handlers/user.go)
Modify `UserHandler` struct to:
- Replace `DB *pgxpool.Pool` with `Querier Querier` (or similar)
- Update `NewUserHandler()` to accept a `Querier` instead of `*pgxpool.Pool`
- Ensure all four handler methods use the `Querier` interface methods instead of calling pgx directly
- Keep the logic of each handler unchanged; only change how it accesses the database

**File**: `user-service/internal/handlers/user.go`

### Step 4: Write unit tests for GetUserProfile (handlers/user_test.go)
Create table-driven tests for `GetUserProfile` covering:
- ✅ Returns 200 OK with user data for valid ID
- ✅ Returns 404 Not Found if user does not exist
- ✅ Returns 500 on database error
- Validate response JSON structure matches `UserProfile` model
- Test with various user ID formats

Use `httptest.NewRecorder()` and `httptest.NewRequest()` to simulate HTTP requests.

**File**: `user-service/internal/handlers/user_test.go`

### Step 5: Write unit tests for CreateUserProfile (handlers/user_test.go)
Create table-driven tests for `CreateUserProfile` covering:
- ✅ Returns 201 Created for new user (INSERT succeeds)
- ✅ Returns 201 for upsert scenario (ON CONFLICT succeeds)
- ✅ Returns 400 Bad Request for invalid JSON payload
- ✅ Returns 400 for missing required fields
- ✅ Returns 500 on database error
- Validate response contains the created user data

**File**: `user-service/internal/handlers/user_test.go`

### Step 6: Write unit tests for GetAllUsers (handlers/user_test.go)
Create table-driven tests for `GetAllUsers` covering:
- ✅ Returns 200 OK with user list (multiple users)
- ✅ Returns 200 OK with empty list (no users)
- ✅ Returns 500 on database error
- Validate response is a JSON array of `UserProfile` objects

**File**: `user-service/internal/handlers/user_test.go`

### Step 7: Write unit tests for DeleteUserProfile (handlers/user_test.go)
Create table-driven tests for `DeleteUserProfile` covering:
- ✅ Returns 200 OK (or appropriate code per current implementation) on successful deletion
- ✅ Returns 500 on database error
- Validate the handler calls `Exec` with correct delete query
- Consider testing the case where the ID doesn't exist (no rows affected)

**File**: `user-service/internal/handlers/user_test.go`

### Step 8: Verify test coverage and integration
Run `go test -cover ./...` to verify coverage meets ≥80% threshold. Adjust test cases as needed to cover uncovered lines.

**Command**: `cd user-service && go test -cover ./...`

---

## Key invariants to preserve

- **Handler signatures**: The exported handler methods (`GetUserProfile`, `CreateUserProfile`, `GetAllUsers`, `DeleteUserProfile`) must remain unchanged
- **API response shapes**: HTTP status codes and JSON response body structure must match current behavior
- **HTTP routing**: The handlers are registered in `cmd/api/main.go`; test file should not modify routing
- **Models**: `UserProfile` struct in `internal/models/user.go` must remain unchanged
- **Database pool**: The global `Pool` variable and `Connect()` function in `internal/db/db.go` are used by `main.go` and must still work for integration tests later
- **pgxpool.Pool initialization**: The handler constructor in production code must still accept `*pgxpool.Pool` (implement via the interface)

---

## Design notes

- **Mock strategy**: Use a minimal mock that implements the Querier interface. Avoid external test libraries if possible; Go's `testing` package is sufficient.
- **Table-driven approach**: Each test function should use a `[]struct { name, scenario, expectedStatus, expectedBody }` pattern for clarity
- **JSON validation**: Use `json.Unmarshal()` to parse response bodies and compare against expected `UserProfile` values
- **Test isolation**: Each test case should be independent; no shared state between tests
