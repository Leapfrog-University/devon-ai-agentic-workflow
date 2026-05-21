# Scripts Directory

Utility scripts for the menu-recommendation project.

---

## `fetch-trello-task.py` — Trello Task Synchronization

### Overview

Automatically synchronizes Trello "To Do" cards assigned to you into the AI-assisted development workflow. Converts each Trello card into a structured `ai/tasks/task_NNN_<slug>.md` file.

**Purpose**: Bridge external team task management (Trello board visibility, due dates, team coordination) with the AI development workflow (task → plan → implement → review).

### How It Works

```
┌─────────────────────┐
│   Trello Board      │
│  "To Do" List       │ ← Reads cards assigned to YOU
└──────────┬──────────┘
           │
           │ (Trello API v1)
           │
           ▼
┌─────────────────────────────────────┐
│  fetch-trello-task.py               │
│  1. Authenticate with Trello API    │
│  2. Fetch current user's ID         │
│  3. Find "To Do" list on board      │
│  4. Get all cards in that list      │
│  5. Filter for cards assigned to YOU│
│  6. For each card:                  │
│     - Extract title, description    │
│     - Fetch acceptance criteria     │
│       (from card's checklists)      │
│     - Get assignees & labels       │
│     - Get due date                 │
│  7. Generate task_N_<slug>.md       │
└──────────┬──────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│  ai/tasks/                           │
│  ├── task_1_user-auth.md            │
│  ├── task_2_add-caching.md          │
│  └── task_N_<slug>.md               │
└──────────────────────────────────────┘
```

### Setup

#### 1. Get Trello API Credentials

1. Go to **[https://trello.com/app-key](https://trello.com/app-key)**
2. Copy your **API Key**
3. Click **"Token"** to generate an auth token
4. Copy the **Token**
5. In your Trello board URL (`https://trello.com/b/{BOARD_ID}/...`), copy your **BOARD_ID**

#### 2. Create `.env` File

In the project root, create a `.env` file:

```env
TRELLO_API_KEY=your_api_key_here
TRELLO_TOKEN=your_token_here
TRELLO_BOARD_ID=your_board_id_here
```

> ⚠️ **Security**: Never commit `.env` to Git. It's already in `.gitignore`.

#### 3. Install Dependencies

```bash
pip install requests python-dotenv
```

Or install from project requirements (if listed):

```bash
pip install -r requirements.txt  # if it exists
```

### Usage

```bash
# From project root
./scripts/fetch-trello-task.py

# Or
python3 scripts/fetch-trello-task.py
```

#### Example Output

```
🔍 Fetching your Trello profile...
✓ Logged in as: Nadeeshan Devon

🔍 Fetching board lists...
✓ Found 'To Do' list

🔍 Fetching cards assigned to you...
✓ Found 2 card(s) assigned to you

✓ Created ai/tasks/task_1_add-unit-tests.md
✓ Created ai/tasks/task_2_optimize-search-performance.md

✅ Generated 2 task file(s) in ai/tasks/
```

### Generated Task File Format

Each Trello card becomes a markdown task file:

**Example**: Trello card #3 titled "Add Authentication Middleware"

Generates: `ai/tasks/task_3_add-authentication-middleware.md`

```markdown
# Task: Add Authentication Middleware

**Trello Card:** https://trello.com/c/abc123xyz/3-add-authentication-middleware

## Goal
Implement JWT-based auth middleware for all API endpoints.

## Acceptance Criteria
- [x] JWT verification endpoint
- [ ] Rate limiting per user
- [ ] Auth error handling
- [ ] Unit tests

## Notes
- Assigned to: Nadeeshan Devon
- Labels: backend, security
- Due date: 2026-05-15
```

### Field Mapping

| Trello Card | Task File |
|---|---|
| Card number | `task_N_...` prefix (e.g., `task_3_`) |
| Card title | `# Task: ...` heading |
| Card URL | `**Trello Card:**` link |
| Card description | `## Goal` section |
| Checklist items | `## Acceptance Criteria` (auto-formatted with `[x]` / `[ ]`) |
| Assigned members | `Assigned to:` in Notes |
| Labels | `Labels:` in Notes |
| Due date | `Due date:` in Notes |

### Workflow Integration

After syncing tasks, follow the standard AI-assisted development workflow:

1. **Task** — You now have `ai/tasks/task_N_<slug>.md` (synced from Trello)
2. **Plan** — Run Claude: `claude "Create a plan for task_N_<slug>.md using ai/prompts/planner.md"`
3. **Implement** — Follow the plan step-by-step
4. **Review** — Use `ai/prompts/reviewer.md` to fill in `ai/reviews/review_N_<slug>.md`
5. **Commit** — Git commit all artifacts (task, plan, review, code)

See **[ai/AI_METHODOLOGY_SUMMARY.md](../ai/AI_METHODOLOGY_SUMMARY.md)** for detailed workflow examples.

### Examples

#### Scenario 1: Sync One Card

1. Create a Trello card in your "To Do" list and **assign it to yourself**
2. Add a checklist with acceptance criteria
3. Run: `./scripts/fetch-trello-task.py`
4. A new task file appears in `ai/tasks/`

#### Scenario 2: Update Card, Re-sync

1. Update Trello card checklist (mark items complete)
2. Add/change labels or due date
3. Run: `./scripts/fetch-trello-task.py` again
4. **Overwrites** the existing task file with fresh data

#### Scenario 3: Multiple Cards

If you have 5 cards assigned to you:

```bash
./scripts/fetch-trello-task.py
# Output: Generated 5 task file(s) in ai/tasks/
```

All 5 cards become separate task files, ready for the plan → implement → review workflow.

### Troubleshooting

#### ❌ "Missing credentials"

```
❌ Missing credentials. Set these environment variables:
   export TRELLO_API_KEY=your_key
   export TRELLO_TOKEN=your_token
   export TRELLO_BOARD_ID=your_board_id
```

**Fix**: Create `.env` with all three credentials (see [Setup](#setup) above).

#### ❌ "'To Do' list not found on board"

```
❌ 'To Do' list not found on board
Available lists: In Progress, Review, Done
```

**Fix**: The script looks for a list named exactly **"To Do"** (case-insensitive). Rename your Trello list to "To Do" or edit the script line 132 to match your list name.

#### ❌ "No cards assigned to you"

```
ℹ️  No cards assigned to you in 'To Do' list
```

**Fix**: On your Trello board, assign a card to yourself (click the card, add yourself as a member), then re-run the script.

#### ❌ HTTP 401 Unauthorized

```
requests.exceptions.HTTPError: 401 Client Error
```

**Fix**: Your Trello credentials are invalid. Regenerate them at [https://trello.com/app-key](https://trello.com/app-key).

### API Details

The script uses **Trello API v1** via these endpoints:

| Endpoint | Purpose |
|---|---|
| `GET /members/me` | Get authenticated user's ID |
| `GET /boards/{id}/lists` | Fetch board's lists |
| `GET /lists/{id}/cards` | Fetch cards in a list (with members) |
| `GET /cards/{id}/checklists` | Fetch card's acceptance criteria |

**Rate Limits**: Trello API is generous for low-traffic scripts. ~180 requests/10 minutes per token. This script makes ~5–10 requests per run, so you can run it frequently without issues.

### Customization

To modify the script for your team's conventions:

- **Change list name** (line 132): Replace `"To Do"` with your list name
- **Modify task file path** (line 112): Change `task_file = Path(...)` to store files elsewhere
- **Add more card fields** (lines 67–110): Extract custom fields from Trello API response

### Is This Script Required?

**No.** The Trello sync is **completely optional**.

You can:
- ✅ Manually create `ai/tasks/task_N_<slug>.md` files (no Trello needed)
- ✅ Use any external task tracker (Jira, Linear, GitHub Issues)
- ✅ Use Trello without this script (cards serve as reminders, tasks are manual)

The script is a **convenience tool** for teams already using Trello.

### Related Documentation

- **Decision Log**: [DEC-007 — Trello task synchronization](../ai/context/decisions_log.md#dec-007--trello-task-synchronization-script-for-ai-workflow)
- **Main Setup**: [CLAUDE.md](../CLAUDE.md#task-management-sync-trello-to-ai-context)
- **AI Workflow**: [ai/AI_METHODOLOGY_SUMMARY.md](../ai/AI_METHODOLOGY_SUMMARY.md)
- **Task Format**: [ai/tasks/task_1_...md](../ai/tasks/) (examples)
