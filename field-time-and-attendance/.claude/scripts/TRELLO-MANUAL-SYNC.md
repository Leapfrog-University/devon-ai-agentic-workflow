# Manual Trello Sync Guide

Quick reference for manually syncing sprint-status.yaml ↔ Trello without auto-scheduling.

---

## ⚡ Quick Start (Copy & Paste)

### Load Credentials
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
```

### Run Sync
```bash
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

That's it! Your Trello board and sprint-status.yaml are now synced.

---

## 📋 Sync Options

### **1. Full Bidirectional Sync (Recommended)**
Syncs both directions: Trello → sprint-status.yaml → Trello
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

**Use this when:**
- You've made changes in both places
- You want everything synchronized
- You're unsure which version is newer

---

### **2. Populate Trello (Overwrite Cards)**
Push sprint-status.yaml → Trello only
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello
```

**Use this when:**
- You made changes to sprint-status.yaml
- You want Trello to match the YAML file
- You're resetting Trello to match source of truth (YAML)

---

### **3. Update YAML from Trello (Overwrite YAML)**
Pull Trello → sprint-status.yaml only
```bash
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello
```

**Use this when:**
- You moved cards on Trello
- You want sprint-status.yaml to match Trello
- You're treating Trello as source of truth

---

## 🔄 Common Workflows

### **Workflow 1: Work in sprint-status.yaml**
```bash
# 1. Edit sprint-status.yaml (change story status)
nano /Users/nadeeshandevon/Samples/bmad-example/_bmad-output/implementation-artifacts/sprint-status.yaml

# 2. Sync to Trello
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello

# Result: Trello cards move to new status lists automatically
```

### **Workflow 2: Work in Trello**
```bash
# 1. Move cards on Trello (change status)
# (done in Trello UI, takes 5 seconds)

# 2. Sync back to YAML
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello

# Result: sprint-status.yaml is updated with new statuses
```

### **Workflow 3: Team Updates (Both Places)**
```bash
# Someone edited YAML, someone moved Trello cards
# Fix both with full sync

source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync

# Both are now in sync
```

---

## 🎯 Step-by-Step Examples

### Example 1: Mark Story as In-Progress

**Method A: Edit YAML**
```bash
# 1. Load env
source /Users/nadeeshandevon/Samples/bmad-example/.env

# 2. Edit sprint-status.yaml
nano /Users/nadeeshandevon/Samples/bmad-example/_bmad-output/implementation-artifacts/sprint-status.yaml

# Find this line:
#   1-1-user-registration-and-profile-storage: backlog
# Change to:
#   1-1-user-registration-and-profile-storage: in-progress

# 3. Save and sync to Trello
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello

# Result: Card on Trello moves to "🔵 In Progress" list
```

**Method B: Use Trello UI**
```bash
# 1. Open Trello board in browser
# 2. Find card "1-1-user-registration-and-profile-storage"
# 3. Drag card from "📋 Backlog" to "🔵 In Progress"
# 4. Sync back to YAML

source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello

# Result: sprint-status.yaml is updated to in-progress
```

---

### Example 2: Mark Story as Done

```bash
# 1. Load env
source /Users/nadeeshandevon/Samples/bmad-example/.env

# 2. Edit YAML to mark done
nano /Users/nadeeshandevon/Samples/bmad-example/_bmad-output/implementation-artifacts/sprint-status.yaml

# Change:
#   4-3-one-tap-clock-in-clock-out-with-visual-feedback: in-progress
# To:
#   4-3-one-tap-clock-in-clock-out-with-visual-feedback: done

# 3. Sync to Trello
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello

# Result: Card moves to "✅ Done" list
```

---

### Example 3: Move Epic to In-Progress

```bash
# 1. Load env
source /Users/nadeeshandevon/Samples/bmad-example/.env

# 2. Mark epic as in-progress in YAML
nano /Users/nadeeshandevon/Samples/bmad-example/_bmad-output/implementation-artifacts/sprint-status.yaml

# Change:
#   epic-1: backlog
# To:
#   epic-1: in-progress

# 3. Sync
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello

# Result: [EPIC] EPIC-1 card moves to "🔵 In Progress"
```

---

## 🛠️ Troubleshooting

### "Trello API key and token required"
```bash
# Check env vars are set
echo $TRELLO_API_KEY
echo $TRELLO_API_TOKEN

# If empty, load .env file first:
source /Users/nadeeshandevon/Samples/bmad-example/.env
```

### "sprint-status.yaml not found"
```bash
# Verify file exists
ls -la /Users/nadeeshandevon/Samples/bmad-example/_bmad-output/implementation-artifacts/sprint-status.yaml

# Then run sync
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync
```

### "Board not found: field-time-and-attendance"
```bash
# Recreate the board and cards
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello

# Or check Trello manually to see if board was deleted
open https://trello.com/
```

### Sync is slow
```bash
# Normal for 45+ cards: ~5-10 seconds
# If >30 seconds: check internet connection
# If stuck: Ctrl+C to stop, try again

# View progress:
source /Users/nadeeshandevon/Samples/bmad-example/.env
python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync 2>&1 | tee sync.log
```

---

## 📊 Status Mapping Reference

When syncing, statuses map like this:

| sprint-status.yaml | Trello List | Icon |
|---|---|---|
| `backlog` | 📋 Backlog | 📋 |
| `ready-for-dev` | 🟡 Ready for Dev | 🟡 |
| `in-progress` | 🔵 In Progress | 🔵 |
| `review` | 🟣 Review | 🟣 |
| `done` | ✅ Done | ✅ |
| `optional` | ⭐ Optional | ⭐ |

---

## 📁 File Locations

```
/Users/nadeeshandevon/Samples/bmad-example/
├── .env                          ← Trello credentials (DO NOT COMMIT)
├── .gitignore                    ← Protects .env
├── .claude/
│   └── scripts/
│       ├── trello-sync.py        ← Sync script (you are here)
│       ├── requirements-trello.txt
│       ├── TRELLO-SYNC-SETUP.md
│       └── TRELLO-MANUAL-SYNC.md
└── _bmad-output/
    └── implementation-artifacts/
        └── sprint-status.yaml    ← Source of truth (sprint data)
```

---

## 🚀 Next Steps

### Option 1: Stay Manual
Keep doing manual syncs when you need them. Great for:
- Small teams
- Infrequent updates
- One person managing both Trello + YAML

### Option 2: Set Up Auto-Sync
Run sync every 5 minutes automatically. Great for:
- Team collaboration
- Frequent updates
- Forget-about-it reliability

To set up auto-sync:
```bash
/schedule "*/5 * * * *" "source /Users/nadeeshandevon/Samples/bmad-example/.env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync"
```

---

## 💡 Tips & Best Practices

1. **Use One as Source of Truth**
   - Prefer editing YAML (more durable, version-controlled)
   - Use Trello for quick status changes
   - Sync regularly to keep both in sync

2. **Full Sync is Safe**
   - `--sync` (bidirectional) is always safe to run
   - Syncs Trello changes first, then YAML changes
   - No data loss

3. **Check Before Large Changes**
   - If you're about to make many changes, sync first
   - Ensures you have latest state from Trello
   - Avoids conflicts

4. **Use Card Names for Reference**
   - Card names match story keys in YAML
   - Easy to cross-reference
   - Use Ctrl+F to find cards quickly

5. **Commit YAML, Not Trello**
   - sprint-status.yaml is your version control
   - Trello is your UI/workflow tool
   - Always commit YAML changes to git

---

## 🔒 Security Notes

- `.env` contains Trello API credentials
- Never commit `.env` to git (it's in .gitignore)
- Never share your TRELLO_API_TOKEN
- Tokens can be revoked anytime at https://trello.com/app-key

---

## Quick Reference Aliases

Add these to your shell profile (`~/.zshrc` or `~/.bashrc`) for faster syncing:

```bash
# Load Trello env
alias trello-env="source /Users/nadeeshandevon/Samples/bmad-example/.env"

# Run full sync
alias trello-sync="trello-env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync"

# Sync to Trello only
alias trello-push="trello-env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-to-trello"

# Sync from Trello only
alias trello-pull="trello-env && python3 /Users/nadeeshandevon/Samples/bmad-example/.claude/scripts/trello-sync.py --sync-from-trello"
```

Then use:
```bash
trello-sync    # Full bidirectional sync
trello-push    # Push to Trello
trello-pull    # Pull from Trello
```

---

For initial setup, see `TRELLO-SYNC-SETUP.md`.
