# Testing Strategy

How to write and run tests for this six-service system. Testing patterns per service and integration level.

---

## Overview

This project has four types of tests:

| Type | Scope | Speed | Frequency | Tools |
|------|-------|-------|-----------|-------|
| **Unit** | Single function/method | <50ms | Every commit | pytest (Python), gotest (Go), vitest (React) |
| **Integration** | Single service + real dependencies (DB, cache) | <1s each | Every commit | Docker Compose + test containers |
| **Service Integration** | Multiple services talking to each other | 5–30s total | Before merge | Docker Compose full stack |
| **E2E** | Full user flow through UI | 30–120s | Nightly or pre-release | Playwright (UI), API calls (backend) |

**Target coverage**: >80% for new code (unit + integration). E2E tests are for critical paths only (not exhaustive).

---

## Unit Tests

### Python (recommendation-service)

**Framework**: `pytest`

**Structure**:
```
recommendation-service/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── llm/
│   │   ├── factory.py
│   │   ├── providers.py
│   ├── agent/
│   │   ├── prompts.py
│   │   ├── executor.py
│   ├── tools/
│   │   ├── menu_tools.py
│   │   ├── web_search_tools.py
├── tests/
│   ├── test_config.py
│   ├── test_llm_factory.py
│   ├── test_agent_executor.py
│   ├── test_menu_tools.py
│   ├── test_web_search_tools.py
│   └── conftest.py (fixtures)
```

**Example: Test LLM factory (provider selection)**

```python
# tests/test_llm_factory.py
import pytest
from app.llm.factory import build_llm
from app.config import settings

def test_build_llm_returns_gemini_when_provider_is_gemini(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    
    llm = build_llm()
    
    assert llm is not None
    assert "gemini" in str(type(llm)).lower()

def test_build_llm_returns_mock_in_test_mode(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "mock")
    
    llm = build_llm()
    
    # Mock LLM has deterministic behavior for testing
    result = llm.invoke("test query")
    assert result is not None

def test_build_llm_raises_error_for_unknown_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "unknown_provider")
    
    with pytest.raises(ValueError):
        build_llm()
```

**Example: Test agent tools (with mocks)**

```python
# tests/test_menu_tools.py
from unittest.mock import Mock, patch
import pytest
from app.tools.menu_tools import MenuSearch, MenuDetails, MenuFilter

@pytest.fixture
def mock_menu_db():
    """Mock menu database"""
    return {
        "item_1": {"name": "Caesar Salad", "price": 12.0, "dietary_tags": ["vegetarian"]},
        "item_2": {"name": "Grilled Salmon", "price": 18.0, "dietary_tags": []},
    }

def test_menu_search_returns_semantic_matches(mock_menu_db):
    """Test semantic search"""
    tool = MenuSearch()
    
    # Mock the pgvector similarity search
    with patch.object(tool, "db") as mock_db:
        mock_db.search_embeddings.return_value = [
            {"id": "item_1", "name": "Caesar Salad", "score": 0.92}
        ]
        
        result = tool.invoke({"query": "something light", "limit": 5})
        
        assert len(result) == 1
        assert result[0]["name"] == "Caesar Salad"

def test_menu_filter_respects_dietary_constraints(mock_menu_db):
    """Test structured filter"""
    tool = MenuFilter()
    
    with patch.object(tool, "db") as mock_db:
        mock_db.filter.return_value = [
            {"id": "item_1", "name": "Caesar Salad", "price": 12.0}
        ]
        
        result = tool.invoke({
            "max_price": 15.0,
            "dietary": ["vegetarian"],
            "category": None
        })
        
        assert all(item["price"] <= 15.0 for item in result)

def test_menu_details_raises_error_for_nonexistent_id(mock_menu_db):
    """Test error handling"""
    tool = MenuDetails()
    
    with patch.object(tool, "db") as mock_db:
        mock_db.get.return_value = None
        
        with pytest.raises(ValueError, match="not found"):
            tool.invoke({"item_id": "nonexistent"})
```

**Run tests**:
```bash
cd recommendation-service
pytest tests/ -v
pytest tests/ --cov=app --cov-report=html  # With coverage
```

### Go Services (menu-service, user-service, web-search-service)

**Framework**: `testing` + `testify` for assertions

**Structure**:
```
menu-service/
├── cmd/api/main.go
├── internal/
│   ├── db/
│   │   ├── db.go
│   │   └── queries.go
│   ├── handlers/
│   │   ├── menu.go
│   │   └── health.go
│   ├── models/
│   │   └── menu.go
├── tests/
│   ├── handlers_test.go
│   ├── db_test.go
│   └── fixtures.go
```

**Example: Test handler (with mocked database)**

```go
// internal/handlers/menu_test.go
package handlers

import (
    "bytes"
    "encoding/json"
    "net/http"
    "net/http/httptest"
    "testing"
    
    "github.com/stretchr/testify/assert"
    "github.com/gin-gonic/gin"
    "myapp/internal/models"
)

func TestGetMenuItems(t *testing.T) {
    // Setup
    router := gin.Default()
    router.GET("/api/v1/menus", GetMenuItems) // Handler under test
    
    // Mock database response
    // (In real test, use test container with real DB)
    
    // Execute
    req, _ := http.NewRequest("GET", "/api/v1/menus", nil)
    w := httptest.NewRecorder()
    router.ServeHTTP(w, req)
    
    // Verify
    assert.Equal(t, http.StatusOK, w.Code)
    
    var items []models.MenuItem
    json.NewDecoder(w.Body).Decode(&items)
    assert.NotEmpty(t, items)
}

func TestGetMenuItemDetail(t *testing.T) {
    router := gin.Default()
    router.GET("/api/v1/menus/:id", GetMenuItem)
    
    req, _ := http.NewRequest("GET", "/api/v1/menus/item_1", nil)
    w := httptest.NewRecorder()
    router.ServeHTTP(w, req)
    
    assert.Equal(t, http.StatusOK, w.Code)
    
    var item models.MenuItem
    json.NewDecoder(w.Body).Decode(&item)
    assert.Equal(t, "item_1", item.ID)
}

func TestGetMenuItem_NotFound(t *testing.T) {
    router := gin.Default()
    router.GET("/api/v1/menus/:id", GetMenuItem)
    
    req, _ := http.NewRequest("GET", "/api/v1/menus/nonexistent", nil)
    w := httptest.NewRecorder()
    router.ServeHTTP(w, req)
    
    assert.Equal(t, http.StatusNotFound, w.Code)
}
```

**Run tests**:
```bash
cd menu-service
go test ./...
go test ./... -v
go test ./... -cover  # With coverage
```

### React (frontend)

**Framework**: `vitest` + `React Testing Library`

**Structure**:
```
frontend/src/
├── components/
│   ├── Dashboard.jsx
│   ├── MenuComponent.jsx
│   ├── UserComponent.jsx
├── __tests__/
│   ├── Dashboard.test.jsx
│   ├── MenuComponent.test.jsx
│   └── UserComponent.test.jsx
```

**Example: Test React component**

```javascript
// src/__tests__/Dashboard.test.jsx
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import Dashboard from "../components/Dashboard";
import * as api from "../api";

vi.mock("../api"); // Mock API calls

describe("Dashboard", () => {
    it("renders recommendation input and submit button", () => {
        render(<Dashboard />);
        
        expect(screen.getByPlaceholderText(/what would you like/i)).toBeInTheDocument();
        expect(screen.getByRole("button", { name: /get recommendation/i })).toBeInTheDocument();
    });
    
    it("submits query and displays recommendation", async () => {
        api.getRecommendation.mockResolvedValue({
            recommendation: "Try the Caesar Salad",
        });
        
        render(<Dashboard />);
        
        const input = screen.getByPlaceholderText(/what would you like/i);
        fireEvent.change(input, { target: { value: "something vegetarian" } });
        
        const submitBtn = screen.getByRole("button", { name: /get recommendation/i });
        fireEvent.click(submitBtn);
        
        await waitFor(() => {
            expect(screen.getByText(/caesar salad/i)).toBeInTheDocument();
        });
    });
    
    it("shows error message on API failure", async () => {
        api.getRecommendation.mockRejectedValue(new Error("API error"));
        
        render(<Dashboard />);
        
        fireEvent.click(screen.getByRole("button", { name: /get recommendation/i }));
        
        await waitFor(() => {
            expect(screen.getByText(/error/i)).toBeInTheDocument();
        });
    });
});
```

**Run tests**:
```bash
cd frontend
npm test
npm test -- --coverage
```

---

## Integration Tests

### Python: Test Agent with Real Tools (Mocked LLM)

```python
# tests/test_agent_integration.py
import pytest
from app.agent.executor import run_agent
from app.tools.menu_tools import MenuSearch, MenuDetails
from unittest.mock import Mock, patch

@pytest.fixture
def agent_with_mocked_llm():
    """Agent using real tools but mocked LLM"""
    mock_llm = Mock()
    # Configure mock to return specific tool-calling sequence
    mock_llm.invoke.return_value = {
        "tool": "menu_search",
        "query": "something vegetarian",
    }
    return mock_llm

def test_agent_can_handle_no_results(agent_with_mocked_llm):
    """Agent gracefully handles empty search results"""
    with patch("app.tools.menu_tools.MenuSearch") as mock_search:
        mock_search.return_value.invoke.return_value = []
        
        result = run_agent(
            query="impossible dietary combo",
            user_profile={"dietary_restrictions": ["vegan", "meat"]},
            llm=agent_with_mocked_llm
        )
        
        assert result["recommendation"]
        assert "unable to find" in result["recommendation"].lower()

def test_agent_respects_user_dietary_profile():
    """Agent injects user profile into search"""
    with patch("app.tools.menu_tools.MenuSearch") as mock_search:
        mock_search.return_value.invoke.return_value = [
            {"name": "Caesar Salad", "dietary_tags": ["vegetarian"]}
        ]
        
        result = run_agent(
            query="something filling",
            user_profile={"dietary_restrictions": ["vegetarian"]},
            llm=Mock()
        )
        
        assert all("vegetarian" in item.get("dietary_tags", []) 
                  for item in result.get("recommended_items", []))
```

### Go: Test Handler with Real DB (Test Container)

```go
// internal/handlers/menu_integration_test.go
package handlers

import (
    "database/sql"
    "testing"
    
    "github.com/testcontainers/testcontainers-go"
    "github.com/testcontainers/testcontainers-go/wait"
    "github.com/stretchr/testify/assert"
)

func setupTestDB(t *testing.T) *sql.DB {
    // Start PostgreSQL in Docker
    ctx := context.Background()
    req := testcontainers.ContainerRequest{
        Image:        "postgres:15",
        ExposedPorts: []string{"5432/tcp"},
        WaitingFor:   wait.ForLog("database system is ready"),
        Env: map[string]string{
            "POSTGRES_PASSWORD": "test",
            "POSTGRES_DB":       "test_menu",
        },
    }
    
    container, _ := testcontainers.GenericContainer(ctx, 
        testcontainers.GenericContainerRequest{
            ContainerRequest: req,
            Started:          true,
        })
    
    // Connect and run migrations
    connStr := "postgres://postgres:test@localhost:5432/test_menu"
    db, _ := sql.Open("postgres", connStr)
    
    return db
}

func TestMenuSearchWithRealDB(t *testing.T) {
    db := setupTestDB(t)
    defer db.Close()
    
    // Insert test data
    db.Exec("INSERT INTO menu_items (id, name, price) VALUES ($1, $2, $3)", 
        "item_1", "Caesar Salad", 12.0)
    
    // Call handler
    items, _ := GetMenuItems(db)
    
    assert.Len(t, items, 1)
    assert.Equal(t, "Caesar Salad", items[0].Name)
}
```

---

## Service Integration Tests

### Test Multiple Services Together

Run `docker-compose` with all services, then test cross-service communication:

```python
# tests/test_e2e_service_integration.py
import pytest
import requests
import time

@pytest.fixture(scope="session")
def docker_compose():
    """Start full stack for integration tests"""
    import subprocess
    
    # Start services
    subprocess.run(
        ["docker", "compose", "--profile", "local", "up", "-d"],
        check=True
    )
    
    # Wait for services to be healthy
    for _ in range(30):  # 30 seconds timeout
        try:
            requests.get("http://localhost:5173/health", timeout=1)
            break
        except:
            time.sleep(1)
    
    yield
    
    # Teardown
    subprocess.run(["docker", "compose", "down"], check=True)

def test_get_recommendation_end_to_end(docker_compose):
    """Test full recommendation flow"""
    # 1. Create user
    user_response = requests.post(
        "http://localhost:8082/api/v1/users",
        json={"name": "Test User", "dietary_preferences": ["vegetarian"]}
    )
    user_id = user_response.json()["id"]
    
    # 2. Get recommendation
    rec_response = requests.post(
        "http://localhost:8000/api/v1/recommendations",
        json={
            "user_id": user_id,
            "query": "something light"
        }
    )
    
    assert rec_response.status_code == 200
    recommendation = rec_response.json()
    assert "recommendation" in recommendation
    assert recommendation["recommendation"]
```

**Run**:
```bash
# Start services
docker compose --profile local up -d

# Run integration tests
cd recommendation-service
pytest tests/test_e2e_service_integration.py -v

# Cleanup
docker compose down
```

---

## E2E Tests (UI + API)

### Playwright: Test Full User Journey

```javascript
// tests/e2e/recommendation_flow.spec.js
import { test, expect } from "@playwright/test";

test.describe("Recommendation Flow", () => {
    test.beforeEach(async ({ page }) => {
        await page.goto("http://localhost:5173");
    });
    
    test("user can get a menu recommendation", async ({ page }) => {
        // 1. Select a user profile
        await page.click('select[name="user"]');
        await page.click('option:has-text("Vegetarian Guest")');
        
        // 2. Type a query
        await page.fill('textarea[placeholder*="What"]', "something light");
        
        // 3. Submit
        await page.click('button:has-text("Get Recommendation")');
        
        // 4. Verify recommendation appears
        await expect(page.locator('text=/recommendation/i')).toBeVisible({ timeout: 5000 });
        
        // 5. Verify it respects dietary preference
        const text = await page.locator('.recommendation').textContent();
        expect(text.toLowerCase()).toContain("vegetarian");
    });
    
    test("shows error when API fails", async ({ page }) => {
        // Mock API failure
        await page.route("**/api/v1/recommendations", route => 
            route.abort("failed")
        );
        
        await page.fill('textarea[placeholder*="What"]', "test");
        await page.click('button:has-text("Get Recommendation")');
        
        await expect(page.locator('text=/error/i')).toBeVisible();
    });
});
```

**Run**:
```bash
# Install Playwright
npm install -D @playwright/test

# Run tests (headless)
npx playwright test tests/e2e/

# Run with UI (see browser)
npx playwright test tests/e2e/ --ui

# Debug single test
npx playwright test tests/e2e/recommendation_flow.spec.js --debug
```

---

## Testing Checklist for New Features

Before committing a new feature:

### Code Coverage
- [ ] New functions have unit tests (>80% coverage)
- [ ] Error paths tested (not just happy path)
- [ ] Edge cases covered (empty input, null, large data)

### Integration
- [ ] Feature works with real dependencies (DB, external APIs)
- [ ] Tests pass with `docker-compose` running all services
- [ ] Service-to-service contracts honored (API responses match expected schema)

### E2E (if user-facing)
- [ ] Happy path tested through UI
- [ ] Error handling tested (API down, invalid input, timeout)
- [ ] Performance acceptable (tests complete in <5s each)

### Agent-Specific (if new agent tools)
- [ ] Tool docstring is clear and sent verbatim to LLM
- [ ] Tool returns structured success/failure response
- [ ] Agent can handle tool failure gracefully (fallback or error message)
- [ ] Agent respects constraints (max_iterations, tool args)

### Configuration
- [ ] Feature works with all `LLM_PROVIDER` values (gemini, bedrock, ollama, mock)
- [ ] Environment variables documented and tested
- [ ] No hardcoded values (ports, URLs, API keys)

---

## Running Tests in CI/CD

### Pre-Commit (Local)

```bash
# Run fast unit tests
pytest tests/unit -v --maxfail=1

# Run Go tests
go test ./...

# Run React tests
npm test -- --passWithNoTests
```

### Before Merge (Full Suite)

```bash
# Start test environment
docker compose --profile local up -d

# Run all tests
pytest tests/ --cov=app
go test ./... -cover
npm test -- --coverage

# Run integration tests
pytest tests/test_e2e_service_integration.py

# Cleanup
docker compose down
```

### Nightly (E2E + Performance)

```bash
# Full E2E with Playwright
npx playwright test tests/e2e/

# Performance benchmarks
pytest tests/benchmarks/ -v

# Load testing (optional)
# k6 run tests/load/api_load_test.js
```

---

## Debugging Failed Tests

### Test won't start (missing dependencies)

```bash
# Reinstall
pip install -r requirements.txt
npm install
go mod download

# Check for missing services
docker ps | grep -E "postgres|redis"
```

### Test times out

```bash
# Increase timeout
pytest tests/slow_test.py --timeout=30

# Check what's hanging
pytest tests/slow_test.py -v --pdb  # Debug mode
```

### Flaky test (passes sometimes, fails others)

**Common causes**: 
- Race condition (test doesn't wait for async operation)
- Non-deterministic LLM output (use temperature=0)
- Timing-dependent assertion

**Solutions**:
```python
# Use waitFor instead of immediate assertions
await waitFor(() => {
    expect(screen.getByText(/recommendation/)).toBeInTheDocument();
}, { timeout: 5000 });

# Use mocked LLM with deterministic output
llm = Mock(return_value="fixed response")
```

---

## Related Decisions & References

- [AI Methodology Part 4: Concerns When Using Claude Code](../AI_METHODOLOGY_SUMMARY.md) — Testing concerns and review gates
- [Coding Guidelines: Python, Go, React patterns](coding_guidelines.md)
- [Architecture: Service layout and deployment](architecture.md)
