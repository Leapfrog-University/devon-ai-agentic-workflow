# 🍽️ AI-Powered Menu Recommendation System

> A **Proof of Concept** microservices system that leverages **Agentic AI** (LangChain + Google Gemini / AWS Bedrock / Ollama) to deliver personalized, dietary-aware restaurant menu recommendations — powered by **semantic vector search**, **MCP (Model Context Protocol)**, and **RAG (Retrieval-Augmented Generation)**.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Services](#services)
- [MCP Protocol Design](#mcp-protocol-design)
- [AI Agent & Tools](#ai-agent--tools)
- [Database Schema](#database-schema)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Running the Project](#running-the-project)
- [LLM Provider Switching](#llm-provider-switching)
- [API Reference](#api-reference)
- [Project Structure](#project-structure)

---

## Overview

This POC demonstrates how **Generative AI** can be integrated into a real-world restaurant system to power intelligent, context-aware menu recommendations. Key capabilities include:

- 🧠 **Agentic AI reasoning** — the LLM dynamically decides which tools to call (menu search, filter, or web enrichment) based on the user's query
- 🔍 **Semantic vector search** — dishes are matched by meaning, not just keywords, using 3072-dimensional Gemini embeddings stored in `pgvector`
- 🌐 **Real-time web enrichment** — the agent fetches nutritional facts, food origins, and health context from the web via Tavily API
- 🔄 **Provider-agnostic LLM** — switch between Google Gemini, AWS Bedrock, OpenAI, or local Ollama (llama3.1) via a single environment variable
- 🏗️ **MCP (Model Context Protocol)** — backend services are exposed as structured AI-callable tools following the MCP server/client pattern

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        User / Admin                         │
└──────────────────────────┬──────────────────────────────────┘
                           │ React UI (Port 5173)
                           ▼
┌──────────────────────────────────────────────────────────────┐
│              Recommendation Service (Port 8000)              │
│         MCP Client · LangChain Agent · FastAPI               │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   AI Agent Loop                      │    │
│  │  User Query → Fetch User Profile → LLM Reasoning    │    │
│  │       ↓ (Tool Calls via MCP Protocol)               │    │
│  │  menu_search · menu_filter · menu_details           │    │
│  │  web_search (Tavily API)                            │    │
│  └──────────────┬─────────────────────┬────────────────┘    │
└─────────────────┼─────────────────────┼────────────────────-┘
                  │                     │
       ┌──────────▼──────────┐ ┌────────▼────────────┐
       │   Menu Service       │ │  Web Search Service  │
       │ MCP Server (Go/Gin)  │ │  (Go/Gin + Tavily)   │
       │     Port 8081        │ │     Port 8083         │
       │  - Semantic Search   │ └─────────────────────-┘
       │  - pgvector          │
       │  - CRUD + Embeddings │
       └──────────┬───────────┘
                  │
       ┌──────────▼───────────┐    ┌───────────────────────┐
       │     PostgreSQL        │    │    User Service        │
       │  + pgvector extension │    │  (Go/Gin) Port 8082   │
       │     Port 5432         │    │  - Dietary Profiles   │
       └───────────────────────┘    └────────────────────────┘
```

---

## Tech Stack

### 🤖 AI / Generative AI
- **Google Gemini 2.0 / 2.5 Flash** — Primary LLM for reasoning and recommendations
- **Google Gemini `embedding-001`** — 3072-dimensional semantic vector embeddings
- **AWS Bedrock** — Managed cloud LLM (production profile)
- **Ollama (llama3.1)** — Local offline LLM (development profile, default model; also supports `mistral-nemo` and other tool-calling capable models)
- **OpenAI GPT-4o-mini** — Optional cloud LLM provider
- **LangChain** — Agentic AI orchestration framework (ReAct tool-calling loop)
- **MCP (Model Context Protocol)** — Server/Client pattern for structured LLM tool interaction
- **RAG (Retrieval-Augmented Generation)** — Context-enriched AI responses from live data
- **Tavily API** — Real-time web search enrichment for AI agent

### 🖥️ Backend
- **Golang (Gin)** — Menu Service, User Service, Web Search Service
- **Python (FastAPI)** — Recommendation & AI Orchestration Service
- **pgvector** — Vector similarity search using the `<=>` cosine operator

### 🗄️ Database
- **PostgreSQL** — Primary relational database
- **pgvector extension** — High-dimensional vector storage and semantic search

### 🎨 Frontend
- **React** — UI framework
- **Vite** — Build tool and development server
- **Vanilla CSS** — Glassmorphism dark-mode design system

### ☁️ Cloud & Infrastructure
- **AWS Bedrock** — Managed LLM inference (production)
- **Docker** — Containerization of all services
- **Docker Compose** — Multi-service local and production orchestration

---

## Services

| Service | Language | Port | Responsibility |
|---|---|---|---|
| `frontend` | React + Vite | 5173 | AI chat UI, menu management, user profiles |
| `menu-service` | Golang (Gin) | 8081 | Menu CRUD, vector embeddings, semantic search — **MCP Server** |
| `user-service` | Golang (Gin) | 8082 | User profiles and dietary preference management |
| `web-search-service` | Golang (Gin) | 8083 | Web search via Tavily API for nutritional enrichment |
| `recommendation-service` | Python (FastAPI) | 8000 | AI agent orchestrator — **MCP Client** |
| `postgres` | PostgreSQL + pgvector | 5432 | Shared database for all services |

---

## MCP Protocol Design

This project implements the **Model Context Protocol (MCP)** pattern to structure how the AI agent interacts with backend services.

### MCP Server — `menu-service`
The Menu Service exposes MCP-compatible endpoints that the AI agent can call as tools:

| Endpoint | Tool Name | Description |
|---|---|---|
| `GET /menu.search` | `menu_search` | Semantic natural language search using pgvector |
| `GET /menu.details` | `menu_details` | Fetch complete details of a specific menu item |
| `GET /menu.filter` | `menu_filter` | Filter by price, dietary tags, or category |

### MCP Client — `recommendation-service`
The Recommendation Service acts as the MCP Client — it hosts the LangChain agent that:
1. Receives the user's natural language query
2. Fetches the user's dietary profile from the User Service
3. Executes a **ReAct reasoning loop**, calling MCP tools as needed
4. Returns a personalized, enriched recommendation

---

## AI Agent & Tools

The agent uses **LangChain's `create_tool_calling_agent`** with a **ReAct loop** (reason → act → observe → repeat):

```python
# 4 tools available to the agent
ALL_TOOLS = [menu_search, menu_details, menu_filter, web_search]
```

### Tool Descriptions

| Tool | When Used | Source |
|---|---|---|
| `menu_search` | Semantic search by description (e.g., "spicy chicken") | Menu Service / pgvector |
| `menu_details` | Full item info (ingredients, price, availability) | Menu Service |
| `menu_filter` | Hard constraints (price limit, dietary tag, category) | Menu Service |
| `web_search` | Nutritional facts, food origin, health benefits | Tavily API |

### Agent Rules (System Prompt)
1. Always query **local menu tools first** before using web search
2. Use `web_search` only to **enrich** recommendations with external context
3. **Strictly respect dietary restrictions** from the user's profile
4. If no items match, apologize and guide the user to adjust their query
5. Be concise, warm, and explain **why** each item fits the user's needs

---

## Database Schema

```sql
-- Enable pgvector for semantic search
CREATE EXTENSION IF NOT EXISTS vector;

-- Menu items with 3072-dim Gemini embeddings
CREATE TABLE menu_items (
    id                  VARCHAR(50)     PRIMARY KEY,
    name                VARCHAR(255)    NOT NULL,
    description         TEXT,
    price               DECIMAL(10, 2),
    category_id         VARCHAR(50),
    availability_status VARCHAR(50),
    embedding           vector(3072)    -- Optimized for Gemini embedding-001
);

-- User profiles with dietary preference arrays
CREATE TABLE user_profiles (
    id                   VARCHAR(50)    PRIMARY KEY,
    name                 VARCHAR(255)   NOT NULL,
    dietary_preferences  TEXT[]         -- e.g., ['vegan', 'gluten-free', 'high-protein']
);
```

**Vector Search Query Example:**
```sql
-- Find the 5 most semantically similar dishes using cosine distance
SELECT id, name, price
FROM menu_items
ORDER BY embedding <=> $1  -- $1 = query embedding vector
LIMIT 5;
```

---

## Getting Started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- A **Google Gemini API Key** — [Get one here](https://aistudio.google.com/app/apikey)
- A **Tavily API Key** — [Get one here](https://tavily.com/) (for web search enrichment)
- *(Optional for production)* AWS credentials with Bedrock access

### Clone the Repository

```bash
git clone <your-repo-url>
cd menu-recommondation
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
# LLM Provider: gemini | ollama | openai | mock
LLM_PROVIDER=gemini

# Google Gemini API Key (required if LLM_PROVIDER=gemini)
GOOGLE_API_KEY=your_google_api_key_here

# Tavily API Key (required for web search enrichment)
TAVILY_API_KEY=your_tavily_api_key_here

# AWS Credentials (required only for production profile with Bedrock)
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_SESSION_TOKEN=your_aws_session_token
AWS_REGION=us-east-1

# Ollama settings (required if LLM_PROVIDER=ollama)
OLLAMA_MODEL=llama3.1

# Trello API Credentials (optional, required only for scripts/fetch-trello-task.py)
# Get these from: https://trello.com/app-key
TRELLO_API_KEY=your_trello_api_key_here
TRELLO_TOKEN=your_trello_token_here
TRELLO_BOARD_ID=your_board_id_here
```

> ⚠️ **Never commit your `.env` file** with real API keys. It is already listed in `.gitignore`.
> 
> **Optional credentials**: TRELLO_* variables are only needed if you plan to use `scripts/fetch-trello-task.py` for task management integration.

---

## Running the Project

### Option 1: Local Development (Gemini or Ollama)

```bash
# Start all services using the local profile
docker compose --profile local up -d --build
```

This starts:
- PostgreSQL + pgvector
- Menu Service (port 8081)
- User Service (port 8082)
- Web Search Service (port 8083)
- Recommendation Service — local mode (port 8000)
- Frontend — React/Vite (port 5173)

### Option 2: Production (AWS Bedrock)

```bash
# Start with the production profile
docker compose --profile prod up -d --build
```

### Stopping Services

```bash
docker compose down
```

### Rebuilding After Code Changes

```bash
docker compose --profile local up -d --build
```

### Checking Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f recommendation-service-local
```

---

## LLM Provider Switching

Switch between LLM providers by setting `LLM_PROVIDER` in your `.env` file:

| Value | Provider | Requirements |
|---|---|---|
| `gemini` | Google Gemini 2.5 Flash | `GOOGLE_API_KEY` |
| `ollama` | Local Ollama (default: `llama3.1`) | Ollama running locally |
| `openai` | OpenAI GPT-4o-mini | `OPENAI_API_KEY` |
| `mock` | Hardcoded fake LLM | None (for testing/CI) |

After changing `LLM_PROVIDER`, restart the recommendation service:

```bash
docker compose --profile local up -d recommendation-service-local
```

---

## API Reference

### Recommendation Service (Port 8000)

#### `GET /health`
Check service status and active LLM provider.

```json
{ "status": "UP", "llm_provider": "gemini" }
```

#### `POST /api/v1/recommendations`
Get AI-powered menu recommendations.

**Request:**
```json
{
  "user_id": "user-123",
  "query": "I want something spicy but dairy-free under $15"
}
```

**Response:**
```json
{
  "llm_provider": "gemini",
  "query": "I want something spicy but dairy-free under $15",
  "applied_dietary_profile": ["dairy-free", "gluten-free"],
  "tools_invoked": [
    { "tool": "menu_filter", "input": { "max_price": 15.0, "dietary": "dairy-free" } },
    { "tool": "web_search", "input": { "query": "health benefits of spicy food" } }
  ],
  "recommendation": "Based on your dairy-free profile, I recommend the **Spicy Basil Chicken** ($12.99)..."
}
```

### Menu Service (Port 8081)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/menu.search?query=&limit=` | Semantic search via pgvector |
| `GET` | `/menu.details?id=` | Full item details |
| `GET` | `/menu.filter?max_price=&dietary=&category=` | Structured filtering |
| `GET` | `/api/v1/menu` | List all menu items |
| `POST` | `/api/v1/menu` | Create menu item (auto-generates embedding) |
| `PUT` | `/api/v1/menu/:id` | Update item (auto-refreshes embedding) |
| `DELETE` | `/api/v1/menu/:id` | Delete menu item |

### User Service (Port 8082)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/users` | List all users |
| `GET` | `/api/v1/users/:id` | Get user with dietary profile |
| `POST` | `/api/v1/users` | Create user |
| `PUT` | `/api/v1/users/:id` | Update dietary preferences |

### Web Search Service (Port 8083)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/search?q=` | Web search via Tavily API |

---

## Project Structure

```
menu-recommondation/
│
├── docker-compose.yml              # Multi-service orchestration (local + prod profiles)
├── .env                            # Environment variables (not committed)
├── ARCHITECTURE.md                 # System architecture documentation
│
├── frontend/                       # React + Vite frontend (glassmorphism dark UI)
│   ├── src/
│   ├── Dockerfile
│   └── package.json
│
├── menu-service/                   # Golang (Gin) — MCP Server, semantic search
│   ├── cmd/
│   ├── internal/
│   │   └── handlers/menu.go
│   ├── Dockerfile
│   └── go.mod
│
├── user-service/                   # Golang (Gin) — User & dietary profile management
│   ├── internal/
│   ├── Dockerfile
│   └── go.mod
│
├── web-search-service/             # Golang (Gin) — Tavily web search proxy
│   ├── internal/
│   ├── Dockerfile
│   └── go.mod
│
├── recommendation-service/         # Python (FastAPI) — MCP Client, LangChain AI agent
│   ├── app/
│   │   ├── local_main.py           # Agent + LLM factory (Gemini/Ollama/OpenAI/mock)
│   │   └── tools.py                # MCP tool definitions for the AI agent
│   └── Dockerfile
│
└── init-scripts/                   # PostgreSQL init SQL (pgvector schema)
```

---

## 📄 License

This project is a **Proof of Concept (POC)** for research and demonstration purposes.

---

*Built with ❤️ using Google Gemini, LangChain, Golang, Python, React, and pgvector.*
