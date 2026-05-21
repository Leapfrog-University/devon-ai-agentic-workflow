# Product Context

## What it is
An AI-powered restaurant menu recommendation system. Users describe what they want in natural language; an LLM agent queries the live menu database and returns a personalised recommendation that respects each user's dietary profile.

## Core user flows
1. **Get a recommendation** — user selects their profile, types a query (e.g. "something light and high-protein"), the agent calls menu tools and returns a narrative recommendation.
2. **Manage menus** — staff CRUD menu items via the Menu page.
3. **Manage users** — staff CRUD user profiles and dietary preferences via the User page.

## Key product decisions
- Dietary preferences are stored on the user profile and injected automatically into every recommendation request — users never have to re-state restrictions.
- The agent autonomously decides which tools to call (semantic search, structured filter, item details, web search) — the UI just sends a plain text query.
- Web search is available for enrichment only (nutrition facts, food origins) — not for finding off-menu items.

## Personas
- **Restaurant guest** — interacts only with the Dashboard; expects natural-language responses.
- **Restaurant staff / admin** — uses the Menu and User management pages.
