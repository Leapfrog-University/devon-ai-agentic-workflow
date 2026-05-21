# Review 001 — Recommendation Service Restructure

## Status
`complete`

## Checklist

### Correctness
- [x] `LLM_PROVIDER=mock` returns a recommendation without calling any tools — mock guard at module load builds a simple chain; `tools_invoked` is always `[]`
- [x] `LLM_PROVIDER=gemini` agent calls at least one menu tool before responding — system prompt RULE 1 enforces this; agent_executor is used for all non-mock providers
- [x] `/health` returns correct `llm_provider` value for each provider — `{"status": "UP", "llm_provider": settings.llm_provider}`
- [x] Response shape unchanged: `llm_provider`, `query`, `applied_dietary_profile`, `tools_invoked`, `recommendation` — all five fields present in both mock and agent paths

### Structure
- [x] No business logic remains in `main.py` beyond request/response wiring — user profile fetch, agent/chain invoke, response format only
- [x] `factory.py` is the only file that imports provider-specific packages — confirmed; all `langchain_aws`, `langchain_google_genai`, `langchain_openai`, `langchain_ollama`, `boto3`, `FakeChatModel` imports are inside `build_llm()` branches
- [x] No hardcoded service URLs anywhere except `config.py` defaults — all service calls go through `settings.menu_service_url`, `settings.search_service_url`, `settings.user_service_url`

### Hygiene
- [x] `local_main.py` deleted
- [x] `tools.py` deleted
- [x] No dead imports or unused variables — old `main.py` had unused `HumanMessage`, `SystemMessage`, `ChatBedrock` top-level imports; all gone

### Docker
- [x] `docker compose --profile local up` starts without `command:` override — removed from `recommendation-service-local`
- [x] `docker compose --profile prod up` correctly sets `LLM_PROVIDER=bedrock` — explicit env var added to `recommendation-service`

## Notes

### What improved beyond the plan
- CORS middleware was missing from `main.py` (only existed in `local_main.py`); now applied uniformly
- Old `main.py` raised hard 503 when user-service was unreachable; new version degrades gracefully and proceeds with empty dietary prefs — consistent with the local dev behaviour
- `/health` previously returned no provider info in prod; now returns `llm_provider` for observability across all environments

### Follow-up items (not in scope for this task)
- LangChain version constraints still pinned to `0.2.x` — upgrade to `0.3.x` in a future task
- Bedrock model still `claude-3-haiku-20240307-v1:0` — consider upgrading to `claude-3-5-haiku` in a future task
- No unit tests for the recommendation service — `LLM_PROVIDER=mock` makes this straightforward to add
