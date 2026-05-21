# Plan 002 — Add API Tests for GetMenuItems Endpoint

## Context

`GetMenuItems` in `menu-service/internal/handlers/menu.go` has no tests. The handler holds a `*pgxpool.Pool` (concrete type), which makes it impossible to inject a fake DB without a real connection. The fix is to extract a `DBQuerier` interface so a mock can be injected in tests. `*pgxpool.Pool` already satisfies the interface, so production wiring in `cmd/api/main.go` requires no change.

## Target file tree

```
menu-service/
└── internal/
    ├── db/
    │   └── querier.go              ← new: DBQuerier interface
    └── handlers/
        ├── menu.go                 ← modified: DB field type *pgxpool.Pool → db.DBQuerier
        └── menu_test.go            ← new: unit tests for GetMenuItems
```

## Step-by-step

1. **Create `internal/db/querier.go`**
   - Define `DBQuerier` interface with a single method: `Query(ctx context.Context, sql string, args ...any) (pgx.Rows, error)`
   - Import `context` and `github.com/jackc/pgx/v5`
   - `*pgxpool.Pool` satisfies this interface — no changes to callers needed

2. **Modify `internal/handlers/menu.go`**
   - Change `MenuHandler.DB` field from `*pgxpool.Pool` to `db.DBQuerier`
   - Change `NewMenuHandler` parameter from `*pgxpool.Pool` to `db.DBQuerier`
   - Remove the `"github.com/jackc/pgx/v5/pgxpool"` import; add `"menu-service/internal/db"`
   - All other handler methods (`CreateMenuItem`, `UpdateMenuItem`, etc.) use `Exec` and `QueryRow`, not `Query` — leave them unchanged for now (they will still compile because `*pgxpool.Pool` passed from `main.go` satisfies the interface at the call site — but see invariants note below)

3. **Create `internal/handlers/menu_test.go`**
   - Implement `mockDB` struct satisfying `db.DBQuerier` — holds a `queryFn` that returns controlled `(pgx.Rows, error)` per call
   - Implement `mockRows` struct satisfying `pgx.Rows` — holds a slice of `models.MenuItem` and a cursor; `Next()` advances cursor, `Scan()` populates the six scanned fields (`ID`, `Name`, `Description`, `Price`, `CategoryID`, `AvailabilityStatus`), remaining `pgx.Rows` methods return zero values
   - Write three test cases using `net/http/httptest` and `github.com/gin-gonic/gin`:
     - **`TestGetMenuItems_Success`** — mockDB returns two items; assert `200`, response is a JSON array with correct `id`, `name`, `price` values
     - **`TestGetMenuItems_Empty`** — mockDB returns zero rows; assert `200`, response body is `null` (Go nil slice marshals as null)
     - **`TestGetMenuItems_DBError`** — mockDB returns an error; assert `500`, response body contains `"failed to query menu items"`

## Key invariants to preserve

- `GET /api/v1/menus` response shape: `200` with `[]MenuItem` (fields: `id`, `name`, `description`, `price`, `category_id`, `availability_status`, `ingredients`)
- `500 {"error": "failed to query menu items"}` on DB failure — exact error string must match (the test asserts it)
- `cmd/api/main.go` calls `handlers.NewMenuHandler(pool)` where `pool` is `*pgxpool.Pool` — this must continue to compile without modification
- `CreateMenuItem`, `UpdateMenuItem`, `DeleteMenuItem`, `SearchMenu`, `GetMenuDetails`, `FilterMenu` are out of scope — do not change their signatures or behaviour

## Note on step 2 scope

Only `GetMenuItems` uses `DB.Query`. The other handlers use `DB.Exec` and `DB.QueryRow`. After step 2, those methods are called on the `db.DBQuerier` interface value — but `DBQuerier` only declares `Query`. This means the other handlers will fail to compile.

**Resolution**: expand `DBQuerier` in step 1 to also include `Exec` and `QueryRow` so all existing handler methods compile. Add them to the interface even though they are not tested in this task.
