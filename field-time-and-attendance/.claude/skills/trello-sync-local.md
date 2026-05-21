# Trello Sync Local Skill

**Purpose:** Manually sync sprint stories to Trello board with full details (acceptance criteria, implementation guidance, etc.)

**Type:** Local utility (runs on your machine, not remote)

---

## Prerequisites

### 1. Get Trello API Credentials

Go to **https://trello.com/app-key** and copy:
- **API Key** (32-char string)
- **API Token** (create new token, name it "FieldTime Sprint Sync")

### 2. Create `.env` File

Create a `.env` file in the project root with your Trello credentials:

```bash
cat > /Users/nadeeshandevon/Samples/bmad-example/.env << 'EOF'
export TRELLO_API_KEY="your-32-char-api-key"
export TRELLO_API_TOKEN="your-api-token"
EOF
```

⚠️ **IMPORTANT:** `.env` is in `.gitignore` — never commit credentials

### 3. Install Dependencies

```bash
python3 -m pip install -r /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/requirements-trello.txt
```

---

## Usage

### Run Sync Manually

```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

This will:
- ✅ Create Trello board "field-time-and-attendance" (auto-creates if missing)
- ✅ Create lists for each status: 📋 Backlog, 🟡 Ready for Dev, 🔵 In Progress, 🟣 Review, ✅ Done
- ✅ Create cards for all stories with **full details:**
  - Story ID & title
  - Acceptance criteria
  - Implementation guidance
  - Architecture context
  - Testing requirements
  - All linked from story markdown files

### Sync Both Directions

If you've moved cards on Trello or updated YAML, sync both ways:

```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

---

## What Gets Synced

### From Story Files → Trello Card

Each Trello card includes:

```
Title: 0-1-initialize-react-native-mobile-project-with-obytes-starter

Description:
[Epic] 0: Project Setup & Infrastructure
[Status] ready-for-dev

Acceptance Criteria:
✓ Project Initialization with Obytes Template
✓ Development Server Validation
✓ iOS Build Validation
[... full AC list ...]

Implementation Guidance:
- Step 1: Initialize Project with Obytes Template
- Step 2: Navigate and Verify Core Files
- Step 3: Validate TypeScript Strict Mode
[... full steps ...]

Dev Notes:
- State Management Setup (Zustand + React Query)
- Routing Structure (expo-router)
- TypeScript Patterns
- Testing Pattern (Jest)
[... full dev notes ...]

File Location:
_bmad-output/implementation-artifacts/0-1-initialize-react-native-...md
```

### Status Mapping

| sprint-status.yaml | Trello List |
|---|---|
| backlog | 📋 Backlog |
| ready-for-dev | 🟡 Ready for Dev |
| in-progress | 🔵 In Progress |
| review | 🟣 Review |
| done | ✅ Done |

---

## Workflow Example

### Day 1: Initial Setup
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

Result: Trello board populated with all 5 sprint stories with full details

### Day 2: Developer Picks Story
- Open Trello
- Read full AC & implementation guide on card
- Drag card from "🟡 Ready for Dev" → "🔵 In Progress"
- Go implement

### Day 3: Story Complete
- Drag card from "🔵 In Progress" → "🟣 Review"
- Run code review
- On approval, drag to "✅ Done"

### Day 4: Sync Back to YAML
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

This updates `sprint-status.yaml` to match Trello card positions

---

## Command Reference

| Command | What It Does |
|---------|--------------|
| `--sync-to-trello` | Populate Trello from story files (one-time or re-sync) |
| `--sync-from-trello` | Pull status changes from Trello back to YAML |
| `--sync` | Bidirectional sync (both directions) |

---

## Troubleshooting

### "Trello API key and token required"
```bash
# Check env vars are loaded
echo $TRELLO_API_KEY
echo $TRELLO_API_TOKEN

# If empty, source .env first
source /Users/nadeeshandevon/Samples/bmad-example/.env
```

### "Board not found"
- Script auto-creates board on first run
- Or create manually on Trello and name it exactly: `field-time-and-attendance`

### "Story file not found"
- Ensure story markdown files exist in `_bmad-output/implementation-artifacts/`
- Files should be named like: `0-1-initialize-react-native-...md`

### Card descriptions truncated
- Trello limits card descriptions to ~16,000 chars
- Script splits large content across card description + checklist items + comments

---

## Tips & Best Practices

✅ **DO:**
- Sync to Trello when you create new stories (populate card details)
- Move cards on Trello, then run `--sync-from-trello` to update YAML
- Update YAML, then run `--sync-to-trello` to refresh Trello
- Use Trello for team visibility, YAML as source of truth

❌ **DON'T:**
- Manually edit card names (sync won't recognize them)
- Edit story files without syncing afterward (Trello gets stale)
- Commit `.env` file with credentials

---

## File Locations

```
/Users/nadeeshandevon/Samples/bmad-example/
├── .env                          ← Your Trello credentials (NOT committed)
├── .claude/
│   └── scripts/
│       ├── trello-sync.py        ← Main sync script
│       ├── requirements-trello.txt
│       └── trello-sync-local.md  ← This file
└── _bmad-output/
    └── implementation-artifacts/
        ├── sprint-status.yaml    ← Source of truth for status
        ├── 0-1-initialize-...md  ← Story details (read by sync)
        ├── 0-2-initialize-...md
        ├── 0-3-set-up-...md
        ├── 0-4-configure-...md
        └── 1-1-user-registration-...md
```

---

## Next Steps

1. ✅ Get Trello API credentials from https://trello.com/app-key
2. ✅ Create `.env` with credentials
3. ✅ Install Python dependencies
4. ✅ Run `--sync-to-trello` to populate board
5. 🎉 Start using Trello + sprint files together!

---

## Questions?

Check the main docs:
- `TRELLO-SYNC-SETUP.md` — Full setup guide
- `TRELLO-MANUAL-SYNC.md` — Manual sync workflows
- `trello-sync.py` — Script source code (edit to customize)
