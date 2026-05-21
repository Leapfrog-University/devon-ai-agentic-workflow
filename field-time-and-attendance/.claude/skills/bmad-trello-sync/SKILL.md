# BMad Trello Sync Skill

**Purpose:** Sync sprint stories to Trello board with full details (acceptance criteria, implementation guidance, dev notes).

**Type:** Local utility skill (runs on your machine)

---

## Quick Start

```bash
# Initial setup (one-time)
/trello-sync --setup

# Sync stories to Trello
/trello-sync

# Pull changes from Trello back to YAML
/trello-sync --sync-from-trello

# Bidirectional sync (safest)
/trello-sync --sync
```

---

## Available Commands

### `--setup` (First Time Only)
Walks you through getting Trello credentials and setting up `.env` file.

```bash
/trello-sync --setup
```

### `--sync-to-trello` or default
Populate/update Trello board from sprint-status.yaml and story markdown files.

```bash
/trello-sync
# or
/trello-sync --sync-to-trello
```

### `--sync-from-trello`
Pull card status changes from Trello back to sprint-status.yaml.

```bash
/trello-sync --sync-from-trello
```

### `--sync` (Recommended)
Bidirectional sync: push stories to Trello, then pull status changes back.

```bash
/trello-sync --sync
```

---

## What Gets Synced

### To Trello
Each story becomes a card with:
- **Title:** Story ID (e.g., "0-1-initialize-react-native...")
- **Status:** Current status from sprint-status.yaml
- **Description:** 
  - Story statement (user story definition)
  - Acceptance criteria (first few ACs)
  - File path to full story details
  - Link to implementation guide

### Status Mapping
| sprint-status.yaml | Trello List |
|---|---|
| backlog | 📋 Backlog |
| ready-for-dev | 🟡 Ready for Dev |
| in-progress | 🔵 In Progress |
| review | 🟣 Review |
| done | ✅ Done |
| optional | ⭐ Optional |

### From Trello
When you move a card to a different list on Trello, the sync script updates sprint-status.yaml to match.

---

## Setup Instructions

### Step 1: Get Trello Credentials (2 min)

Go to **https://trello.com/app-key**
1. Copy your **API Key** (32-character string)
2. Click **"Tokens"** → Create a new token
3. Name it "FieldTime Sprint Sync"
4. Copy your **API Token**

### Step 2: Set Up Credentials (1 min)

Run the setup command:
```bash
/trello-sync --setup
```

Or manually create `.env` file in project root:
```bash
cat > .env << 'EOF'
export TRELLO_API_KEY="your-32-char-api-key-here"
export TRELLO_API_TOKEN="your-api-token-here"
EOF
```

⚠️ **IMPORTANT:** `.env` is in `.gitignore` — never commit credentials

### Step 3: Install Dependencies (1 min)

```bash
python3 -m pip install -r .claude/scripts/requirements-trello.txt
```

### Step 4: Sync to Trello (1 min)

```bash
/trello-sync
```

This will:
- ✅ Create Trello board "field-time-and-attendance" (auto-creates if missing)
- ✅ Create lists for each status
- ✅ Create cards for all sprint stories with full details

---

## Workflow Example

### Day 1: Initial Setup
```bash
/trello-sync --setup    # Get credentials
/trello-sync            # Populate Trello with stories
```

Result: Trello board has all stories as 🟡 Ready for Dev cards

### Day 2: Development Starts
- Open Trello
- Read story details on card (acceptance criteria, implementation guide)
- Drag card: 🟡 Ready for Dev → 🔵 In Progress
- Go implement

### Day 3: Complete & Review
- Drag card: 🔵 In Progress → 🟣 Review
- Run code review
- On approval, drag to ✅ Done

### Day 4: Keep Everything in Sync
After moving cards on Trello:
```bash
/trello-sync --sync-from-trello
```

Or after updating sprint-status.yaml:
```bash
/trello-sync --sync-to-trello
```

Or to ensure both are in perfect sync:
```bash
/trello-sync --sync
```

---

## File Locations

```
project-root/
├── .env                          ← Your Trello credentials (NOT committed)
├── .gitignore                    ← Protects .env
├── .claude/
│   └── skills/
│       └── bmad-trello-sync/     ← This skill
│           ├── SKILL.md
│           ├── run.sh
│           └── customize.toml
├── .claude/scripts/
│   ├── trello-sync.py            ← Main sync script
│   └── requirements-trello.txt
└── _bmad-output/
    └── implementation-artifacts/
        ├── sprint-status.yaml    ← Status source of truth
        ├── 0-1-initialize-...md  ← Story details (synced to Trello)
        ├── 0-2-initialize-...md
        ├── 0-3-set-up-...md
        ├── 0-4-configure-...md
        └── 1-1-user-registration-...md
```

---

## Troubleshooting

### "Trello API key and token required"
```bash
# Check if env vars are loaded
echo $TRELLO_API_KEY
echo $TRELLO_API_TOKEN

# If empty, load .env:
source .env
```

### ".env file not found"
```bash
# Run setup wizard
/trello-sync --setup

# Or create manually with your credentials
```

### "Board not found: field-time-and-attendance"
- Script auto-creates board on first run
- Or create manually on Trello and name it exactly: `field-time-and-attendance`

### "Story file not found"
- Story markdown files should exist in `_bmad-output/implementation-artifacts/`
- Files are created by `/bmad-create-story`
- Named like: `0-1-initialize-react-native-...md`

### "Python packages missing"
```bash
python3 -m pip install -r .claude/scripts/requirements-trello.txt
```

---

## Tips & Best Practices

✅ **DO:**
- Run `/trello-sync` after creating new stories with `/bmad-create-story`
- Use Trello for team visibility and status tracking
- Use `sprint-status.yaml` as the source of truth
- Run `/trello-sync --sync` regularly to keep both in sync

❌ **DON'T:**
- Edit card names on Trello (sync won't recognize them)
- Delete cards on Trello (update status in YAML instead)
- Commit `.env` file with credentials
- Store secrets in sprint-status.yaml

---

## How It Works

1. **Read Stories** — Script reads `sprint-status.yaml` for story list and status
2. **Load Details** — Script reads detailed story markdown files for full content
3. **Create/Update Cards** — Script creates Trello cards with full story details
4. **Sync Status** — Cards are organized into lists by status
5. **Pull Changes** — Script reads card positions from Trello and updates YAML

All syncs are **idempotent** — running the same sync twice produces the same result (no duplicates, no data loss).

---

## Next Steps

1. **Setup:** Run `/trello-sync --setup`
2. **Sync:** Run `/trello-sync` to populate Trello
3. **Use:** Move cards on Trello as you work
4. **Keep in sync:** Run `/trello-sync --sync` daily

---

## Questions?

- **Full Trello setup guide:** See `.claude/scripts/TRELLO-SYNC-SETUP.md`
- **Script source:** See `.claude/scripts/trello-sync.py`
- **Quick start:** See `TRELLO-QUICK-START.md` in project root
