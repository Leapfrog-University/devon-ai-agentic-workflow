# Food Menu Recommendation System — Architecture

## Overview

A microservices-based food recommendation system that leverages a **Multi-Model AI Agent** (Gemini/Gemma) to provide personalized, dietary-aware menu suggestions. The system integrates real-time menu data, user profiles, and external web-based nutritional context.

---

## Technology Stack

| Layer | Technology |
|---|---|
| **Frontend** | React (Vite), Vanilla CSS (Glassmorphism) |
| **Menu Service** | Golang (Gin), Postgres, pgvector |
| **User Service** | Golang (Gin), Postgres |
| **Search Service** | Golang (Gin), Tavily API |
| **Recommendation Service** | Python (FastAPI, LangChain, Gemini/Ollama) |
| **Intelligence** | Google Gemini 2.0/1.5 & Gemma 3 (via Ollama) |
| **Embeddings** | Google `gemini-embedding-001` (3072 Dimensions) |
| **Database** | PostgreSQL + `pgvector` extension |

---

## System Components

### 1. Web Application — `frontend/` (Port 5173)
A modern React dashboard with a premium dark-mode aesthetic.
- **AI Chat Assistant**: Interactive interface to query recommendations.
- **Menu Management**: Full CRUD operations for dishes with automated embedding updates.
- **User Management**: Profile and dietary preference management.

### 2. Menu Service — `menu-service/` (Port 8081)
The source of truth for the food catalog. Acts as an **MCP Server** for the agent.
- **Automatic Embeddings**: Generates 3072-dim vectors for dishes using Gemini API on every Create/Update.
- **Semantic Search**: Uses pgvector's `<=>` operator for lightning-fast dietary-aware matching.
- **CRUD**: Full management of the `menu_items` table.

### 3. User Service — `user-service/` (Port 8082)
Manages user identity and health constraints.
- **Dietary Profiles**: Stores preferences like "vegan", "gluten-free", or "high-protein" as text arrays.
- **Persistence**: PostgreSQL backend for user data.

### 4. Web Search Service — `web-search-service/` (Port 8083) [NEW]
Enriches recommendations with external knowledge.
- **Tool Logic**: Connects to the **Tavily API** to find nutritional facts, food origins, and health benefits.
- **Contextualization**: Provides the "Why" behind a recommendation (e.g., "Pad Thai originated in...").

### 5. Recommendation Service — `recommendation-service/` (Port 8000)
The orchestrator (MCP Client).
- **Agent Loop**: Uses LangChain's `AgentExecutor` to strategically call tools.
- **Provider Agnostic**: Supports **Gemini** (Cloud) and **Ollama/Gemma 3** (Local).
- **Tools**: `menu_search`, `menu_details`, `menu_filter`, and `web_search`.

---

## Data Flow

```mermaid
graph TD
    User((User/Admin)) -->|React UI| Frontend[Frontend Port 5173]
    Frontend -->|POST auth/query| RecService[Recommendation Service Port 8000]
    
    RecService -->|Fetch Context| UserService[User Service Port 8082]
    RecService -->|Thinking Loop| LLM{Gemini / Gemma 3}
    
    LLM -->|Tool Call| MenuSearch[Menu Service Port 8081]
    LLM -->|Tool Call| WebSearch[Search Service Port 8083]
    
    MenuSearch -->|Vector Search| DB[(Postgres + pgvector)]
    UserService -->|Query Profile| DB
```

---

## Data Architecture

### PostgreSQL Schema
The database uses `pgvector` for high-dimensional semantic search.

```sql
-- pgvector for gemini-embedding-001
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE menu_items (
    id                  VARCHAR(50) PRIMARY KEY,
    name                VARCHAR(255) NOT NULL,
    description         TEXT,
    price               DECIMAL(10, 2),
    category_id         VARCHAR(50),
    availability_status VARCHAR(50),
    embedding           vector(3072)   -- Optimized for Gemini
);

CREATE TABLE user_profiles (
    id                   VARCHAR(50) PRIMARY KEY,
    name                 VARCHAR(255) NOT NULL,
    dietary_preferences  TEXT[]        -- Array for easy matching
);
```

---

## Local Development & Debugging

The project is optimized for VS Code with a **Compound Launch Profile**:
1. **Launch All Services**: Starts Menu, User, Search, and Recommendation services simultaneously.
2. **Environment**: Managed via `.vscode/launch.json` including `GOOGLE_API_KEY` and `TAVILY_API_KEY`.
3. **Database**: Managed via `docker-compose.yml` for easy setup.

### How to Switch Models
To swap between Cloud and Local AI, change the `LLM_PROVIDER` environment variable:
- `gemini`: Uses Google Cloud (fastest, requires API key).
- `ollama`: Uses local Gemma 3 (private, requires Ollama running).
