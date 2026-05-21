# BMad JIRA Sync Skill

**Purpose:** Sync sprint stories to JIRA board with full details (acceptance criteria, implementation guidance, dev notes).

**Type:** Local utility skill (runs on your machine)

---

## Quick Start

```bash
# Initial setup (one-time)
/jira-sync --setup

# Sync stories to JIRA
/jira-sync

# Pull changes from JIRA back to YAML
/jira-sync --sync-from-jira

# Bidirectional sync (safest)
/jira-sync --sync
```

---

## Available Commands

### `--setup` (First Time Only)
Walks you through getting JIRA credentials and setting up `.env` file.

```bash
/jira-sync --setup
```

### `--sync-to-jira` or default
Populate/update JIRA board from sprint-status.yaml and story markdown files. Creates all sprints (Sprint 0, 1, 2) and assigns stories.

```bash
/jira-sync
# or
/jira-sync --sync-to-jira
```

### `--sync-from-jira`
Pull issue status changes from JIRA back to sprint-status.yaml.

```bash
/jira-sync --sync-from-jira
```

### `--sync` (Recommended)
Bidirectional sync: push stories to JIRA, then pull status changes back.

```bash
/jira-sync --sync
```

---

## What Gets Synced

### To JIRA
Each story becomes an issue with:
- **Summary:** Story ID (e.g., "0-1 Initialize React Native...")
- **Issue Type:** Task
- **Status:** Current status from sprint-status.yaml
- **Description:** 
  - Story statement (user story definition)
  - Acceptance criteria
  - File path to full story details
  - Link to implementation guide
- **Sprint:** Auto-assigned to active sprint (if configured)

### Status Mapping
| sprint-status.yaml | JIRA Status |
|---|---|
| backlog | Backlog |
| ready-for-dev | To Do |
| in-progress | In Progress |
| review | In Review |
| done | Done |
| optional | Backlog (tagged: optional) |

### From JIRA
When you change an issue status in JIRA, the sync script updates sprint-status.yaml to match.

---

## Setup Instructions

### Step 1: Get JIRA Credentials (3 min)

1. **Go to your JIRA instance** (e.g., `https://your-domain.atlassian.net`)
2. **Create an API token:**
   - Click your profile picture → Settings
   - Click **Security** → API tokens
   - Click **Create API token**
   - Name it "Sprint Sync"
   - Copy the token
3. **Get your email** — the email associated with your JIRA account
4. **Get your base URL** — your JIRA instance URL (e.g., `https://your-domain.atlassian.net`)
5. **Get your project key** — visible in JIRA URLs (e.g., `PROJ` in `/browse/PROJ-123`)

### Step 2: Set Up Credentials (1 min)

Run the setup command:
```bash
/jira-sync --setup
```

Or manually create `.env` file in project root:
```bash
cat > .env << 'EOF'
export JIRA_BASE_URL="https://your-domain.atlassian.net"
export JIRA_EMAIL="your-email@company.com"
export JIRA_API_TOKEN="your-api-token-here"
export JIRA_PROJECT_KEY="PROJ"
EOF
```

⚠️ **IMPORTANT:** `.env` is in `.gitignore` — never commit credentials

### Step 3: Install Dependencies (1 min)

```bash
python3 -m pip install -r .claude/scripts/requirements-jira.txt
```

### Step 4: Sync to JIRA (1 min)

```bash
/jira-sync
```

This will:
- ✅ Create issues in your JIRA project for all sprint stories
- ✅ Set statuses based on sprint-status.yaml
- ✅ Populate descriptions with full story details

---

## Workflow Example

### Day 1: Initial Setup
```bash
/jira-sync --setup    # Get credentials
/jira-sync            # Populate JIRA with all sprints and stories
```

Result: JIRA project has 3 sprints (Sprint 0, 1, 2) with all stories as Task issues with subtasks for acceptance criteria. Sprint 0 is activated by default.

### Day 2: Sprint 0 Development Starts
- Open JIRA → Sprint 0 (4 stories: Project Setup & Infrastructure)
- Read story details on issue (acceptance criteria, implementation guide)
- Drag issue: To Do → In Progress
- Go implement (create React Native project, NestJS backend, Docker, CI/CD)

### Day 3: Sprint 0 Complete & Review
- Drag stories: In Progress → In Review
- Run code review
- On approval, drag to Done

### Day 4: Sprint 1 Starts (Auth, Multi-Tenancy)
After Sprint 0 is done:
```bash
/jira-sync --sync
```
Then activate Sprint 1 in JIRA board.

### Keep Everything in Sync
After changing issue statuses in JIRA:
```bash
/jira-sync --sync-from-jira
```

Or after updating sprint-status.yaml:
```bash
/jira-sync --sync-to-jira
```

Or to ensure both are in perfect sync:
```bash
/jira-sync --sync
```

---

## File Locations

```
project-root/
├── .env                          ← Your JIRA credentials (NOT committed)
├── .gitignore                    ← Protects .env
├── .claude/
│   └── skills/
│       └── bmad-jira-sync/       ← This skill
│           ├── SKILL.md
│           ├── run.sh
│           └── customize.toml
├── .claude/scripts/
│   ├── jira-sync.py              ← Main sync script
│   └── requirements-jira.txt
└── _bmad-output/
    └── implementation-artifacts/
        ├── sprint-status.yaml    ← Status source of truth
        ├── 0-1-initialize-...md  ← Story details (synced to JIRA)
        ├── 0-2-initialize-...md
        ├── 0-3-set-up-...md
        ├── 0-4-configure-...md
        └── 1-1-user-registration-...md
```

---

## Troubleshooting

### "JIRA credentials required"
```bash
# Check if env vars are loaded
echo $JIRA_BASE_URL
echo $JIRA_EMAIL
echo $JIRA_API_TOKEN
echo $JIRA_PROJECT_KEY

# If empty, load .env:
source .env
```

### ".env file not found"
```bash
# Run setup wizard
/jira-sync --setup

# Or create manually with your credentials
```

### "Project not found"
- Make sure JIRA_PROJECT_KEY matches your JIRA project (e.g., `PROJ`)
- Verify you have access to the project
- Check that your API token has necessary permissions

### "Story file not found"
- Story markdown files should exist in `_bmad-output/implementation-artifacts/`
- Files are created by `/bmad-create-story`
- Named like: `0-1-initialize-react-native-...md`

### "Python packages missing"
```bash
python3 -m pip install -r .claude/scripts/requirements-jira.txt
```

### "Unable to authenticate"
- Verify your JIRA_EMAIL and JIRA_API_TOKEN are correct
- API tokens expire — create a new one if needed
- Check that your account has API token creation permissions

---

## Tips & Best Practices

✅ **DO:**
- Run `/jira-sync` after creating new stories with `/bmad-create-story`
- Use JIRA for team visibility and status tracking
- Use `sprint-status.yaml` as the source of truth
- Run `/jira-sync --sync` regularly to keep both in sync
- Set up a recurring sync: `/schedule "*/15 * * * *" "/jira-sync --sync"`

❌ **DON'T:**
- Edit issue summaries in JIRA manually (sync won't recognize them)
- Delete issues in JIRA (update status in YAML instead)
- Commit `.env` file with credentials
- Store secrets in sprint-status.yaml

---

## How It Works

1. **Read Stories** — Script reads `sprint-status.yaml` for story list and status
2. **Load Details** — Script reads detailed story markdown files for full content
3. **Create/Update Issues** — Script creates JIRA issues with full story details
4. **Sync Status** — Issues are updated with current status from YAML
5. **Pull Changes** — Script reads issue statuses from JIRA and updates YAML

All syncs are **idempotent** — running the same sync twice produces the same result (no duplicates, no data loss).

---

## Differences from Trello Sync

- **JIRA uses projects** instead of boards
- **JIRA uses issue keys** (e.g., PROJ-1) as unique identifiers
- **Status transitions** follow JIRA workflow rules
- **No list creation** — JIRA statuses are predefined
- **API authentication** uses email + API token instead of key + token

---

## Next Steps

1. **Setup:** Run `/jira-sync --setup`
2. **Sync:** Run `/jira-sync` to populate JIRA
3. **Use:** Move issues in JIRA as you work
4. **Keep in sync:** Run `/jira-sync --sync` regularly

---

## Questions?

- **Full JIRA setup guide:** See `.claude/scripts/JIRA-SYNC-SETUP.md`
- **Script source:** See `.claude/scripts/jira-sync.py`
- **Quick start:** See `JIRA-QUICK-START.md` in project root
