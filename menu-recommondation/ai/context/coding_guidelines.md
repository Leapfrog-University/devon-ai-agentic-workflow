# Coding Guidelines

## Python (recommendation-service)

- FastAPI route handlers are thin — delegate logic to service/agent modules, not inline
- Use `pydantic.BaseModel` for all request/response shapes
- Lazy-import LLM provider packages inside `build_llm()` so missing optional deps don't crash startup
- LangChain tool docstrings are part of the contract — they are sent verbatim to the LLM; keep them precise and imperative

## Go (menu-service, user-service, web-search-service)

- All three services share the same internal layout: `cmd/api/main.go` → router + CORS + DB init, `internal/handlers/` → Gin handlers, `internal/models/` → structs, `internal/db/` → pgx pool
- Handlers return `c.JSON(...)` directly — no separate response-wrapper type
- pgx pool is created once at startup and shared; never open a new connection per request

## Frontend (React/Vite)

- State lives in the component that owns the data; no global state manager
- API base URLs are hardcoded constants at the top of each component file — no shared API client yet
- Glassmorphism dark theme is in `App.css`; component-level styles go in the same `.css` file as the component

## API design

- All REST paths follow `/api/v1/<resource>` convention
- MCP tool endpoints on menu-service use dot-notation: `/menu.search`, `/menu.details`, `/menu.filter`
- Health checks at `/health` on every service; return `{"status": "UP"}`

## Environment & config

- All secrets come from environment variables or `.env` — never hardcoded
- `LLM_PROVIDER` is the single switch to change the AI backend; no other code changes needed
- Docker Compose injects service discovery URLs (e.g. `http://menu-service:8081`); local dev defaults to `localhost`
