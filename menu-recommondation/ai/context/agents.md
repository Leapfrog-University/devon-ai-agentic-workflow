# Agent Patterns for This Project

Documentation of how agentic (tool-calling) code works in the menu recommendation system.

---

## Overview

The recommendation service uses a **ReAct agent** (Reasoning + Acting loop) to autonomously choose which tools to call based on user queries. This document explains the patterns and constraints specific to this project.

**Related Decision**: [DEC-002 — LangChain ReAct agent over direct LLM calls](decisions_log.md)

---

## Why LangChain ReAct?

**Decision (DEC-002)**: Use LangChain `create_tool_calling_agent` + `AgentExecutor` instead of manual tool orchestration.

**Rationale**:
- User queries vary widely ("something vegetarian", "high protein under $12", "surprise me with seafood")
- Hard-coding a tool sequence (search → filter → details) doesn't handle all cases
- Agent autonomously decides which tools to call and when to stop
- New query patterns don't require code changes; just retrain/prompt adjustment

**Trade-off**:
- Non-deterministic: Same query may produce different tool sequences
- Bounded by `max_iterations` to prevent runaway loops
- Requires careful prompt engineering and tool docstrings (see below)

**Upgrade Path**: If multi-agent coordination or branching workflows emerge, migrate to LangGraph (no code changes to individual agents, just composition layer).

---

## Agent Architecture

### Service Entry Point

```
POST /api/v1/recommendations
├── Load user profile (dietary preferences)
├── Inject profile into system prompt
├── Create agent with tools:
│   ├── menu_search(query, limit)
│   ├── menu_details(item_id)
│   ├── menu_filter(max_price, dietary, category)
│   └── web_search(query)
└── Run agent.invoke() with max_iterations=5
```

### Tools and Their Contracts

**Tool docstrings are part of the LLM contract** — they are sent verbatim to the model. Keep them precise and imperative.

#### `menu_search(query: str, limit: int = 5) -> List[MenuItem]`

```python
"""Search menu items by semantic similarity.

Args:
  query: Natural language description (e.g. 'something light and high-protein')
  limit: Max results to return (default 5)

Returns:
  List of menu items ranked by relevance. Use menu_details() to get full nutritional info.
  Returns empty list if no semantic matches found.
"""
```

**When agent should use this**: Semantic queries that don't match structured filters ("something light", "comfort food", "summer dish")

#### `menu_details(item_id: str) -> MenuItem`

```python
"""Fetch full details for a menu item.

Args:
  item_id: UUID of menu item

Returns:
  Full record: name, description, price, dietary_tags, category, availability, nutrition_facts.
  Raises NotFoundError if item_id doesn't exist.
"""
```

**When agent should use this**: When user asks follow-up questions about a specific item ("how much protein?" "is it available?" "what's in it?")

#### `menu_filter(max_price: Optional[float], dietary: Optional[List[str]], category: Optional[str]) -> List[MenuItem]`

```python
"""Filter menu items by structured criteria.

Args:
  max_price: Max price in dollars (e.g. 12.50). None = no limit.
  dietary: List of dietary restrictions to satisfy (e.g. ['vegan', 'gluten-free']). All must be satisfied.
  category: Single category filter (e.g. 'appetizer', 'dessert'). None = all categories.

Returns:
  List of items matching ALL criteria. Empty list if no matches.
"""
```

**When agent should use this**: Structured constraints ("under $12 and vegan", "gluten-free desserts")

#### `web_search(query: str) -> List[SearchResult]`

```python
"""Search the web for supplementary information (nutrition facts, food origins, recipes).

Args:
  query: Search query (e.g. 'salmon omega-3 content', 'truffle origin')

Returns:
  List of web search results (title, snippet, url).
  Use sparingly — only for enrichment, not to find off-menu items.
"""
```

**When agent should use this**: Nutritional facts, allergen info, food origins not in menu database. **Never use to recommend items not on the menu.**

---

## Agent Configuration

### Max Iterations: Why 5?

```python
max_iterations = 5  # Hard limit on tool-calling loop
```

**Rationale**:
- Menu recommendation queries typically need ≤3 tool calls (search + details + maybe filter)
- 5 iterations provides buffer for complex queries without risk of runaway loops
- Beyond 5 iterations usually indicates agent confusion (bad prompt, tool misbehavior)

**Adjustment rule**:
- If logs show agent hitting iteration limit frequently → increase to 7, debug the prompt
- If agent finishing in 1-2 iterations consistently → 5 is fine
- Never set to ∞ or >10 without explicit approval

### Temperature

```python
llm = ChatOpenAI(temperature=0)  # Deterministic tool selection
```

**Rationale**:
- Temperature=0 makes tool selection deterministic (same query → same tool sequence)
- Makes debugging easier; flaky tests indicate tool/prompt bugs, not randomness
- Production recommendation quality doesn't benefit from randomness

---

## Structured Agent Output

**Important**: Agent returns both the final text and metadata for observability.

```python
# Example agent response structure
{
    "recommendation": "I found a grilled salmon salad...",
    "tools_called": ["menu_search", "menu_details"],
    "iterations": 2,
    "final_tool_results": [
        {"tool": "menu_search", "query": "light salmon", "results_count": 3},
        {"tool": "menu_details", "item_id": "item_42", "found": True}
    ]
}
```

This enables logging and monitoring (see Observability section below).

---

## Prompt Engineering Patterns

### System Prompt Structure

```
You are a helpful restaurant menu recommendation assistant.

Your job:
1. Understand user dietary preferences (injected below)
2. Use available tools to find the best menu items
3. Return a friendly, narrative recommendation

Dietary profile of the user:
- Vegetarian: {user.vegetarian}
- Allergens to avoid: {user.allergens}
- Preferred cuisines: {user.preferred_cuisines}

Available tools:
- menu_search: Semantic search ("something light")
- menu_details: Fetch full item info
- menu_filter: Structured filter (price, dietary)
- web_search: Enrichment only (nutrition, origin)

Constraints:
- DO recommend items from the menu
- DON'T make up off-menu items
- DO use web_search for nutrition/allergy facts
- DON'T use web_search to find alternative items
- Keep recommendation to 2-3 sentences
```

### Few-Shot Examples in Prompt

```
Example 1:
User: "Something vegetarian and under $10"
Thought: User wants vegetarian + price constraint
Action: menu_filter(dietary=['vegetarian'], max_price=10.00)
Observation: [5 items returned]
Thought: I found 5 vegetarian items under $10. Let me get details on the top 2
Action: menu_details('item_22')
Action: menu_details('item_37')
Observation: Full details fetched
Final: "Here are two great options..."

Example 2:
User: "Tell me about the tuna special"
Thought: User wants details about a specific item
Action: menu_search('tuna special', limit=1)
Observation: [item_55 returned]
Action: menu_details('item_55')
Observation: Full record with price, nutrition, allergens
Final: "The tuna special is..."
```

---

## Common Failure Modes & Mitigations

### Failure Mode 1: Agent Calls Web Search Excessively

**Symptom**: Every recommendation query triggers 3+ web_search calls

**Root Cause**: System prompt doesn't constrain web search, or tool docstring is too inviting

**Mitigation**:
- Add explicit rule: "Use web_search only if nutrition/allergen info is not in the menu database"
- Monitor `tools_called` logs; alert if `web_search` appears in >30% of requests
- Review tool docstring; remove words like "detailed" or "comprehensive"

### Failure Mode 2: Agent Repeats the Same Tool Call

**Symptom**: Agent calls `menu_search("light")` → gets 5 results → calls `menu_search("light")` again

**Root Cause**: Agent doesn't understand that repeating the call won't change results

**Mitigation**:
- Tool docstring should say "Returns empty list if no semantic matches found" (implies: calling again with same query is pointless)
- Add to system prompt: "If a tool returns the same result twice, stop calling it"

### Failure Mode 3: Agent Hallucinates Item IDs

**Symptom**: Agent calls `menu_details('fake_id_12345')` with non-existent IDs

**Root Cause**: LLM inventing data instead of using tool results

**Mitigation**:
- Tool must raise `NotFoundError` when ID doesn't exist
- Agent's tool execution should return error message clearly: `{success: False, error: "Item not found"}`
- System prompt: "Only call menu_details() with item IDs returned by other tools"

### Failure Mode 4: Agent Gets Stuck in Loop (Hits max_iterations)

**Symptom**: Agent hits 5 iterations without resolving the query

**Root Cause**: Query is ambiguous, or tools aren't providing enough signal

**Mitigation**:
- Log the full iteration history with timestamps
- Alert if >10% of queries hit iteration limit
- If persistent: Review system prompt and user query; consider adding clarifying question

---

## Observability & Logging

Every agent execution should log:

1. **Input**: User query, user profile (dietary), LLM provider, model version
2. **Iteration trace**: For each of 5 iterations, log:
   - Agent's planned action (which tool, with which args)
   - Tool result (success/failure, data returned, latency)
   - Agent's reasoning (excerpt from "Thought" line)
3. **Output**: Final recommendation, tools_called list, iteration count, total latency
4. **Errors**: Any tool failures, iteration limit hit, parsing errors

### Logging Template

```python
import logging

logger = logging.getLogger(__name__)

logger.info(
    "agent.start",
    user_id=user_id,
    query=query,
    llm_provider=config.LLM_PROVIDER,
    model=config.MODEL_ID,
)

for iteration in range(max_iterations):
    logger.info(
        f"agent.iteration_{iteration}",
        planned_action=action,
        action_args=args,
    )
    
    result = executor.run(action, args)
    
    logger.info(
        f"agent.tool_result_{iteration}",
        tool=action,
        success=result.success,
        duration_ms=result.duration_ms,
        result_count=len(result.data) if result.success else 0,
    )
    
    if result.error:
        logger.warning(
            f"agent.tool_failed",
            tool=action,
            error=result.error,
        )
        break

logger.info(
    "agent.complete",
    iterations=final_iteration_count,
    tools_called=list(tools_used),
    duration_ms=total_duration,
    status="success" if result.success else "failed",
)
```

### Metrics to Track

```
agent.requests_total           # Counter: total recommendation requests
agent.iterations_histogram     # Histogram: iterations per request (want median ~2)
agent.tool_calls_total         # Counter per tool: how many times each tool called
agent.tool_failure_rate        # Gauge: % of tool calls that fail
agent.duration_seconds         # Histogram: end-to-end latency (should be <2s)
agent.web_search_rate          # Gauge: % of requests using web_search (want <20%)
```

Alert on:
- `agent.tool_failure_rate > 5%` — indicates tool integration issue
- `agent.duration_seconds > 3s` (p95) — indicates slow tool or LLM
- `agent.iterations_histogram.median > 3` — agent inefficiency

---

## Testing Agent Behavior

### Unit Tests: Mock Tools

```python
def test_agent_respects_dietary_preference():
    # User is vegetarian
    user_profile = {"vegetarian": True}
    
    # Mock the tools
    with mock.patch("menu_search") as mock_search:
        mock_search.return_value = [
            {"name": "Caesar Salad", "dietary_tags": ["vegetarian"]},
            {"name": "Grilled Chicken", "dietary_tags": []},
        ]
        
        result = agent.recommend("something filling", user_profile)
        
        # Agent should recommend salad, not chicken
        assert "Caesar Salad" in result["recommendation"]
        assert "Chicken" not in result["recommendation"]
```

### Integration Tests: Real Tools, Mocked LLM

```python
def test_agent_handles_no_results():
    # User asks for impossible combo
    result = agent.recommend(
        "vegan AND meat-based dish",
        user_profile={}
    )
    
    # Should handle gracefully (not error)
    assert result["recommendation"] is not None
    assert "unable to find" in result["recommendation"].lower()
```

### E2E Tests: Real Tools, Real LLM (slow, infrequent)

```python
@pytest.mark.slow  # Run nightly, not on every commit
def test_agent_e2e_real_recommendation():
    # Real menu, real LLM
    result = agent.recommend(
        "something vegetarian under $15",
        user_profile={"dietary_restrictions": ["vegetarian"]}
    )
    
    assert result["recommendation"]
    assert len(result["tools_called"]) > 0
    assert result["iterations"] <= 5
    assert all(item in menu_db for item in result["recommended_items"])
```

---

## Prompt Tuning Workflow

If agent quality degrades:

1. **Collect examples**: Save 10 queries where agent made poor choices
2. **Analyze**: For each, log the iteration trace — where did agent go wrong?
3. **Identify pattern**: "Agent always calls web_search first" or "Agent confuses filter args"
4. **Hypothesize**: Prompt is ambiguous, tool docstring is unclear, or temperature needs adjustment
5. **Test fix**: Update prompt/docstring/config
6. **Measure**: Compare recommendation quality before/after on those 10 queries
7. **Roll out**: Merge if improvement is clear

---

## Related Decisions & References

- [DEC-002: LangChain ReAct agent over direct LLM calls](decisions_log.md)
- [Architecture: Agent tool definitions](architecture.md)
- [AI Methodology Part 5: Agentic Code Best Practices](../AI_METHODOLOGY_SUMMARY.md)
- [Coding Guidelines: Python patterns](coding_guidelines.md)
