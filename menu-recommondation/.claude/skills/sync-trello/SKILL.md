---
name: sync-trello
description: Sync Trello board tasks to ai/tasks/ directory for AI-assisted development workflows
---

# Sync Trello Tasks

Fetches "To Do" cards assigned to you from your Trello board and creates/updates task files in `ai/tasks/` as markdown files.

## How It Works

- Reads from your Trello board's "To Do" list
- Creates one task file per card: `ai/tasks/task_NNN_*.md`
- Includes task description, acceptance criteria (from checklists), and metadata
- Updates existing task files if the Trello card changes

## Prerequisites

Your `.env` file must have Trello credentials:
```
TRELLO_API_KEY=your_api_key
TRELLO_TOKEN=your_token
TRELLO_BOARD_ID=your_board_id
```

See `scripts/fetch-trello-task.py` for detailed setup instructions.

## Run It

!`python3 scripts/fetch-trello-task.py`

## Why Use This

- **Workflow integration**: Keep Trello and Claude Code in sync automatically
- **Context awareness**: All tasks available in Claude sessions without manual copying
- **CLAUDE.md aligned**: Follows the structured AI-assisted development methodology
- **One-command sync**: Quick refresh of your task list
