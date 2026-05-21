# Trello Sync Setup Guide

Bidirectional sync between `sprint-status.yaml` and a Trello board.

## Quick Start

### Step 1: Get Trello API Credentials

1. Go to https://trello.com/app-key
2. Copy your **API Key**
3. Click "Tokens" link and create a token (name it "FieldTime Sprint Sync")
4. Copy your **API Token**

### Step 2: Set Environment Variables

Edit `.env` file:
```bash
nano /Users/nadeeshandevon/Samples/bmad-example/.env
```

Add:
```bash
export TRELLO_API_KEY="your-api-key-here"
export TRELLO_API_TOKEN="your-api-token-here"
```

### Step 3: Install Dependencies

```bash
python3 -m pip install -r /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/requirements-trello.txt
```

### Step 4: Run Initial Sync

```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

This will:
- Create a Trello board called "field-time-and-attendance" (if it doesn't exist)
- Create lists for each status (📋 Backlog, 🟡 Ready for Dev, 🔵 In Progress, 🟣 Review, ✅ Done, ⭐ Optional)
- Create cards for all 45 stories and 8 epics from your sprint-status.yaml

---

## Usage

### One-Time Population (→ Trello)
Populate Trello from sprint-status.yaml:
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

### Sync from Trello (← Trello)
Pull status changes from Trello back to sprint-status.yaml:
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello
```

### Bidirectional Sync (↔)
Run both syncs (recommended for regular use):
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

---

## Scheduled Sync (Auto-Update Every 5 Minutes)

Set up automatic sync using Claude Code's `/schedule` skill:

```
/schedule "*/5 * * * *" "source /Users/nadeeshandevon/Samples/bmad-example/.env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync"
```

This will:
- Run every 5 minutes
- Sync Trello → sprint-status.yaml
- Sync sprint-status.yaml → Trello
- Keep both in sync automatically

**Or** use a cron job:
```bash
*/5 * * * * source /Users/nadeeshandevon/Samples/bmad-example/.env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

---

## How It Works

### Status Mapping

The script maps statuses between sprint-status.yaml and Trello lists:

| sprint-status.yaml | Trello List |
|---|---|
| `backlog` | 📋 Backlog |
| `ready-for-dev` | 🟡 Ready for Dev |
| `in-progress` | 🔵 In Progress |
| `review` | 🟣 Review |
| `done` | ✅ Done |
| `optional` | ⭐ Optional |

### Card Types

1. **Epic Cards**: `[EPIC] EPIC-0` (for tracking entire epics)
2. **Story Cards**: `0-1-user-registration` (one per story)
3. **Retrospective Cards**: `[RETRO] EPIC-0-RETROSPECTIVE`

### Card Descriptions

Each card includes:
- Card type (Epic, Story, or Retrospective)
- Current status from sprint-status.yaml

---

## Workflow Example

### Day 1: Initial Setup
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
# Result: Trello board is populated with all 45 stories
```

### Day 2-3: Development
- Developer works on stories
- Developer updates `sprint-status.yaml` (or moves cards on Trello)
- Every 5 minutes, sync runs automatically

**Option A: Update sprint-status.yaml**
```yaml
development_status:
  0-1-initialize-react-native-mobile-project: ready-for-dev
  0-2-initialize-nestjs-backend: in-progress
```
→ Next sync updates Trello cards to match

**Option B: Move cards in Trello**
- Drag card from "Backlog" to "In Progress"
- Next sync (in ≤5 min) updates sprint-status.yaml

---

## Troubleshooting

### "Trello API key and token required"
```bash
# Check your env vars are set
echo $TRELLO_API_KEY
echo $TRELLO_API_TOKEN

# If empty, load .env file first:
source /Users/nadeeshandevon/Samples/bmad-example/.env
```

### "Board not found: field-time-and-attendance"
- Script will auto-create the board on first run with `--sync-to-trello`
- Or create it manually on Trello and name it exactly "field-time-and-attendance"

### Cards not syncing back
- Ensure cards are named correctly (exact match of story key in sprint-status.yaml)
- If you rename cards on Trello, they won't sync back (consider using labels instead)

### Rate limiting
- Trello allows ~180 requests per 10 seconds
- Syncing 45 stories should take <5 seconds
- If you see rate limit errors, increase the sync interval to 10+ minutes

---

## API Limits

**Trello free tier:**
- Unlimited boards and lists
- Unlimited cards
- Rate limit: ~180 requests per 10 seconds
- Perfect for this use case

---

## File Locations

```
/Users/nadeeshandevon/Samples/bmad-example/
├── .env                          ← Trello credentials (DO NOT COMMIT)
├── .gitignore                    ← Protects .env
├── .claude/
│   └── scripts/
│       ├── trello-sync.py        ← Sync script
│       ├── requirements-trello.txt
│       ├── TRELLO-SYNC-SETUP.md
│       └── TRELLO-MANUAL-SYNC.md
└── _bmad-output/
    └── implementation-artifacts/
        └── sprint-status.yaml    ← Source of truth (sprint data)
```

---

## Next Steps

1. ✅ Set up API credentials
2. ✅ Install dependencies
3. ✅ Run initial sync
4. ✅ Set up auto-sync schedule (optional)
5. 🎉 Start using Trello + sprint-status.yaml together!

---

## Questions?

The script is self-contained. Edit `trello-sync.py` to:
- Change board name: `TRELLO_BOARD_NAME = "my-board"`
- Adjust status mapping: `STATUS_TO_LIST` dict
- Add custom label colors
- Filter epics or stories

All parameters are at the top of the file.

For manual sync workflow, see `TRELLO-MANUAL-SYNC.md`.
