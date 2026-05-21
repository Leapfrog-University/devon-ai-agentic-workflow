# Trello Sync - Quick Start Guide

Sync your sprint stories to Trello with full details in 3 steps.

## Step 1: Set Up Credentials (2 min)

Get your Trello API credentials:
```bash
# Go to https://trello.com/app-key
# Copy API Key
# Click "Tokens" → create new token
# Copy API Token
```

Create `.env` file with your credentials:
```bash
cat > /Users/nadeeshandevon/Samples/bmad-example/.env << 'EOF'
export TRELLO_API_KEY="your-api-key-here"
export TRELLO_API_TOKEN="your-api-token-here"
EOF
```

## Step 2: Install Dependencies (1 min)

```bash
python3 -m pip install -r /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/requirements-trello.txt
```

## Step 3: Sync to Trello (1 min)

```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

**That's it!** Your Trello board is now populated with all 5 sprint stories.

---

## What You Get

Each Trello card includes:
- ✅ Story title (e.g., "0-1-initialize-react-native...")
- ✅ Current status (ready-for-dev, in-progress, etc.)
- ✅ Story statement (user story definition)
- ✅ Acceptance criteria (AC-1, AC-2, etc.)
- ✅ Link to full story file with:
  - Implementation guidance (step-by-step)
  - Architecture decisions
  - Code examples
  - Testing requirements
  - Dev notes

---

## Using Trello

### Move Card = Update Status

Drag card from one list to another:
- 📋 **Backlog** → Not ready
- 🟡 **Ready for Dev** → Ready to work on
- 🔵 **In Progress** → Developer working on it
- 🟣 **Review** → Ready for code review
- ✅ **Done** → Complete

### Keep YAML & Trello in Sync

**If you update Trello cards:**
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello
```
This updates `sprint-status.yaml` to match your Trello board.

**If you update YAML:**
```bash
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```
This updates Trello cards to match YAML.

---

## Commands

| Command | What It Does |
|---------|--------------|
| `--sync-to-trello` | Push story details to Trello |
| `--sync-from-trello` | Pull card status changes back to YAML |
| `--sync` | Bidirectional (both directions) |

---

## Example Workflow

**Day 1: Setup**
```bash
source ~/.env && python3 scripts/trello-sync.py --sync-to-trello
# Result: Trello board has all 5 stories ready-for-dev
```

**Day 2: Start Development**
- Open Trello
- Read story details on card
- Drag card: 🟡 Ready for Dev → 🔵 In Progress
- Go implement

**Day 3: Complete & Review**
- Drag card: 🔵 In Progress → 🟣 Review
- Run code review
- If approved, drag to ✅ Done

**Day 4: Keep Sync**
```bash
source ~/.env && python3 scripts/trello-sync.py --sync-from-trello
# Updates sprint-status.yaml with card positions
```

---

## Full Documentation

For more details, see:
- `.claude/scripts/TRELLO-SYNC-SETUP.md` — Full setup with options
- `.claude/scripts/trello-sync-local.md` — Local skill documentation
- `.claude/scripts/trello-sync.py` — Script source code

---

## Troubleshooting

**"Trello API key and token required"**
```bash
echo $TRELLO_API_KEY  # Check if set
source ~/.env        # Load from .env
```

**"Board not found"**
- Script auto-creates on first run
- Or create manually on Trello and name it: `field-time-and-attendance`

**"Story file not found"**
- Story markdown files should exist in `_bmad-output/implementation-artifacts/`
- Named like: `0-1-initialize-react-native-...md`

---

## Tips

✅ **DO:**
- Sync to Trello after creating new stories
- Use Trello for team visibility
- Use YAML as source of truth

❌ **DON'T:**
- Edit card titles on Trello (sync won't recognize them)
- Commit `.env` file

---

**Ready to go?** Run Step 1-3 above and your Trello board will be live! 🚀
