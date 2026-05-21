# Plan 001 — Recommendation Service Restructure

## Target file tree

```
recommendation-service/app/
├── __init__.py
├── config.py               ← pydantic-settings; all env vars in one place
├── main.py                 ← unified FastAPI entry point (replaces both old files)
├── llm/
│   ├── __init__.py
│   └── factory.py          ← build_llm() — one if-branch per provider
├── agent/
│   ├── __init__.py
│   ├── prompts.py          ← agent_prompt (ChatPromptTemplate)
│   └── executor.py         ← build_agent_executor(llm) → AgentExecutor
└── tools/
    ├── __init__.py         ← re-exports ALL_TOOLS
    └── menu_tools.py       ← @tool functions (moved from tools.py)
```

## Step-by-step

1. **Create `app/config.py`**
   - `pydantic_settings.BaseSettings` with fields: `llm_provider`, `google_api_key`, `gemini_model`, `openai_api_key`, `ollama_url`, `ollama_model`, `aws_region`, `user_service_url`, `menu_service_url`, `search_service_url`
   - Module-level `settings = Settings()` singleton

2. **Create `app/llm/factory.py`**
   - `build_llm() -> BaseChatModel`
   - One `if provider == "..."` branch per provider; lazy-import provider package inside branch
   - Providers: `bedrock`, `gemini`, `openai`, `ollama`, fallback `mock`

3. **Create `app/agent/prompts.py`**
   - Single `agent_prompt = ChatPromptTemplate.from_messages([...])` — verbatim copy of the prompt from `local_main.py` (the version that includes `web_search` in the rules)

4. **Create `app/agent/executor.py`**
   - `build_agent_executor(llm) -> AgentExecutor`
   - Calls `llm.bind_tools(ALL_TOOLS)`, `create_tool_calling_agent`, `AgentExecutor(..., max_iterations=5, return_intermediate_steps=True)`

5. **Create `app/tools/menu_tools.py`**
   - Move `@tool` functions from `tools.py`; replace `os.getenv(...)` URL reads with `settings.menu_service_url` / `settings.search_service_url`

6. **Create `app/tools/__init__.py`**
   - `from app.tools.menu_tools import ALL_TOOLS`

7. **Rewrite `app/main.py`**
   - CORS middleware, `RecommendationRequest`, `/health`, `/api/v1/recommendations`
   - At module load: `llm = build_llm()`; if `mock` build simple chain, else `build_agent_executor(llm)`
   - Graceful degradation when user-service unavailable (same as `local_main.py`)

8. **Update `requirements.txt`** — add `pydantic-settings>=2.0.0`

9. **Update `docker-compose.yml`**
   - `recommendation-service` (prod profile): add `LLM_PROVIDER: bedrock`
   - `recommendation-service-local` (local profile): remove `command:` override

10. **Delete** `app/local_main.py`, `app/tools.py`

11. **Update `CLAUDE.md`** — remove `local_main` reference; point to unified `app.main:app`

## Key invariants to preserve
- Mock provider must not call `bind_tools` (FakeChatModel does not support it)
- Tool docstrings must not be changed — they are the LLM's tool contract
- All existing API response fields must remain (`llm_provider`, `query`, `applied_dietary_profile`, `tools_invoked`, `recommendation`)
