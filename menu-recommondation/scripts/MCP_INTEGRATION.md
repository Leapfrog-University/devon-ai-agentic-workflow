# MCP Tool Integration & Secure Credential Management

Advanced guide for integrating `fetch-trello-task.py` as an MCP (Model Context Protocol) server and managing Trello credentials securely across teams and environments.

---

## Part 1: MCP Tool Integration

### What is MCP?

**Model Context Protocol (MCP)** allows Claude to call external tools via a standardized interface. Instead of running the script manually, Claude can invoke it automatically during development sessions.

**Benefits**:
- 🤖 Claude automatically syncs Trello tasks at session start
- 🔄 No manual script execution needed
- 🔗 Integrated into the AI workflow seamlessly
- 📊 Claude can parse task files directly without user intervention

### Architecture: MCP Server Wrapper

```
┌──────────────────────────────────┐
│   Claude Code (CLI)              │
│   or Claude in IDE Extension     │
└────────────────┬─────────────────┘
                 │ (MCP Protocol)
                 │ stdio/HTTP
                 ▼
┌──────────────────────────────────┐
│  MCP Server (Python)             │
│  - Tool: fetch_trello_tasks      │
│  - Tool: list_trello_boards      │
│  - Tool: update_task_status      │
└────────────────┬─────────────────┘
                 │ (Python subprocess)
                 ▼
┌──────────────────────────────────┐
│  fetch-trello-task.py            │
│  (existing script)               │
└────────────────┬─────────────────┘
                 │ (Trello API)
                 ▼
┌──────────────────────────────────┐
│  Trello API v1                   │
│  https://api.trello.com/1        │
└──────────────────────────────────┘
```

### Creating an MCP Server for Trello Integration

#### Step 1: Create `scripts/mcp_trello_server.py`

```python
#!/usr/bin/env python3
"""
MCP Server for Trello task synchronization.
Allows Claude to fetch and manage tasks via MCP protocol.
"""

import os
import json
import subprocess
from typing import Any
from pathlib import Path

# MCP SDK (install: pip install anthropic-sdk)
from mcp.server import Server
from mcp.types import Tool, TextContent, ToolResult
from mcp.server.stdio import stdio_server


# Initialize MCP server
server = Server("trello-task-manager")


@server.tool()
def fetch_trello_tasks() -> ToolResult:
    """
    Fetch Trello tasks assigned to the current user and sync to ai/tasks/.
    
    Returns:
        ToolResult with success/failure status and generated task files
    """
    try:
        # Run the existing fetch-trello-task.py script
        result = subprocess.run(
            ["python3", "scripts/fetch-trello-task.py"],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=Path(__file__).parent.parent
        )
        
        if result.returncode != 0:
            return ToolResult(
                content=[TextContent(type="text", text=f"Error: {result.stderr}")],
                is_error=True
            )
        
        output = result.stdout
        # Parse task file count from output
        task_count = output.count("Created")
        
        return ToolResult(
            content=[TextContent(
                type="text", 
                text=f"✅ Successfully synced {task_count} tasks\n\n{output}"
            )],
            is_error=False
        )
    except Exception as e:
        return ToolResult(
            content=[TextContent(type="text", text=f"Error running script: {str(e)}")],
            is_error=True
        )


@server.tool()
def list_task_files() -> ToolResult:
    """
    List all task files currently in ai/tasks/ directory.
    
    Returns:
        ToolResult with list of task files and their status
    """
    try:
        tasks_dir = Path(__file__).parent.parent / "ai" / "tasks"
        if not tasks_dir.exists():
            return ToolResult(
                content=[TextContent(type="text", text="No tasks directory found")],
                is_error=False
            )
        
        task_files = sorted(tasks_dir.glob("task_*.md"))
        task_list = "\n".join([f"- {f.name}" for f in task_files])
        
        return ToolResult(
            content=[TextContent(
                type="text",
                text=f"Found {len(task_files)} task(s):\n\n{task_list}"
            )],
            is_error=False
        )
    except Exception as e:
        return ToolResult(
            content=[TextContent(type="text", text=f"Error: {str(e)}")],
            is_error=True
        )


@server.tool()
def get_task_content(task_file: str) -> ToolResult:
    """
    Read and return the content of a specific task file.
    
    Args:
        task_file: Filename (e.g., 'task_1_feature-name.md')
    
    Returns:
        ToolResult with task content
    """
    try:
        task_path = (
            Path(__file__).parent.parent 
            / "ai" / "tasks" 
            / task_file
        )
        
        if not task_path.exists():
            return ToolResult(
                content=[TextContent(type="text", text=f"Task file not found: {task_file}")],
                is_error=True
            )
        
        content = task_path.read_text()
        return ToolResult(
            content=[TextContent(type="text", text=content)],
            is_error=False
        )
    except Exception as e:
        return ToolResult(
            content=[TextContent(type="text", text=f"Error reading file: {str(e)}")],
            is_error=True
        )


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, {"tools": server.tools})


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

#### Step 2: Configure MCP Server in `.claude/settings.json`

```json
{
  "mcp_servers": {
    "trello": {
      "command": "python3",
      "args": ["scripts/mcp_trello_server.py"],
      "enabled": true,
      "auto_start": true
    }
  }
}
```

#### Step 3: Use in Claude Code

```bash
# Start Claude Code
claude

# Claude now has access to:
# - fetch_trello_tasks() → syncs Trello cards
# - list_task_files() → shows all tasks
# - get_task_content(task_file) → reads specific task
```

### Claude Prompt Using MCP Tools

```
I need to start a new development session. Please:
1. Use the fetch_trello_tasks tool to sync my Trello board
2. List the tasks using list_task_files
3. For the first task, get its content and create a plan using ai/prompts/planner.md
```

Claude will automatically:
```
✓ Call fetch_trello_tasks → syncs from Trello
✓ Call list_task_files → lists all tasks
✓ Call get_task_content → reads task_1_*.md
✓ Creates plan file ai/plans/plan_1_*.md
```

---

## Part 2: Secure Credential Management

### Problem: Keeping Trello Credentials Secret

**Current approach** (less secure):
```env
# .env (git-ignored but still on developer's machine)
TRELLO_API_KEY=abc123...
TRELLO_TOKEN=xyz789...
TRELLO_BOARD_ID=board123
```

**Issues**:
- ❌ Credentials stored in plain text on disk
- ❌ Risk of accidental commit if `.gitignore` fails
- ❌ No audit trail of who accessed credentials
- ❌ Difficult to rotate credentials across team
- ❌ Hard to manage across CI/CD environments

### Solution 1: Environment Variable Secrets (CI/CD)

#### GitHub Actions

```yaml
# .github/workflows/sync-tasks.yml
name: Sync Trello Tasks

on:
  schedule:
    # Run daily at 9 AM UTC
    - cron: '0 9 * * *'
  workflow_dispatch:

jobs:
  sync-trello:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: pip install requests python-dotenv
      
      - name: Sync Trello tasks
        env:
          TRELLO_API_KEY: ${{ secrets.TRELLO_API_KEY }}
          TRELLO_TOKEN: ${{ secrets.TRELLO_TOKEN }}
          TRELLO_BOARD_ID: ${{ secrets.TRELLO_BOARD_ID }}
        run: python scripts/fetch-trello-task.py
      
      - name: Create Pull Request with synced tasks
        uses: peter-evans/create-pull-request@v4
        with:
          commit-message: 'chore: sync Trello tasks'
          branch: trello-sync/${{ github.run_id }}
          title: 'Sync Trello tasks'
          body: 'Automated sync of Trello "To Do" cards'
```

**Setup GitHub Secrets**:
```bash
# In GitHub repo → Settings → Secrets → Actions
# Add three secrets:
# - TRELLO_API_KEY
# - TRELLO_TOKEN
# - TRELLO_BOARD_ID
```

**Benefits**:
- ✅ Credentials never on developer machines
- ✅ Audit trail of when/what synced
- ✅ Automatic daily sync via CI/CD
- ✅ Easy credential rotation (update secret, re-run workflow)
- ✅ Works in any CI/CD system (GitHub, GitLab, Jenkins, CircleCI)

### Solution 2: Local Credential Storage (OS Keyring)

#### Enhanced `fetch-trello-task.py` with Keyring Support

```python
#!/usr/bin/env python3
import os
import sys
import keyring  # pip install keyring
from pathlib import Path
from dotenv import load_dotenv

def get_credentials():
    """
    Get Trello credentials from multiple sources (in order of priority):
    1. Environment variables
    2. OS Keyring
    3. .env file (fallback for local dev)
    """
    
    # Try environment variables first
    trello_key = os.getenv("TRELLO_API_KEY")
    trello_token = os.getenv("TRELLO_TOKEN")
    board_id = os.getenv("TRELLO_BOARD_ID")
    
    if all([trello_key, trello_token, board_id]):
        return trello_key, trello_token, board_id
    
    # Try OS Keyring (macOS Keychain, Windows Credential Manager, Linux Secret Service)
    try:
        trello_key = trello_key or keyring.get_password("trello", "api_key")
        trello_token = trello_token or keyring.get_password("trello", "token")
        board_id = board_id or keyring.get_password("trello", "board_id")
        
        if all([trello_key, trello_token, board_id]):
            return trello_key, trello_token, board_id
    except Exception:
        pass
    
    # Fallback to .env file
    load_dotenv(".env.local")  # Use .env.local instead of .env
    trello_key = trello_key or os.getenv("TRELLO_API_KEY")
    trello_token = trello_token or os.getenv("TRELLO_TOKEN")
    board_id = board_id or os.getenv("TRELLO_BOARD_ID")
    
    if not all([trello_key, trello_token, board_id]):
        print("❌ Missing Trello credentials")
        print("Set via: export TRELLO_API_KEY=... or use:")
        print("  python scripts/store-credentials.py")
        sys.exit(1)
    
    return trello_key, trello_token, board_id

# In main():
TRELLO_KEY, TRELLO_TOKEN, BOARD_ID = get_credentials()
```

#### Store Credentials in Keyring

Create `scripts/store-credentials.py`:

```python
#!/usr/bin/env python3
"""
Store Trello credentials securely in OS keyring.
Run once: python scripts/store-credentials.py
"""

import keyring
import getpass
import sys

def main():
    print("🔐 Storing Trello credentials in OS keyring...")
    
    api_key = getpass.getpass("Enter TRELLO_API_KEY: ")
    if not api_key:
        print("❌ API key required")
        sys.exit(1)
    
    token = getpass.getpass("Enter TRELLO_TOKEN: ")
    if not token:
        print("❌ Token required")
        sys.exit(1)
    
    board_id = getpass.getpass("Enter TRELLO_BOARD_ID: ")
    if not board_id:
        print("❌ Board ID required")
        sys.exit(1)
    
    # Store in keyring
    keyring.set_password("trello", "api_key", api_key)
    keyring.set_password("trello", "token", token)
    keyring.set_password("trello", "board_id", board_id)
    
    print("✅ Credentials stored securely in OS keyring")
    print("\nYour credentials are now saved to:")
    print("  macOS: ~/Library/Keychains/login.keychain-db")
    print("  Windows: Credential Manager")
    print("  Linux: Secret Service (GNOME Keyring, KDE Wallet)")
    print("\nYou can now delete .env.local if it exists")

if __name__ == "__main__":
    main()
```

**Setup**:

```bash
# First time only
pip install keyring
python scripts/store-credentials.py

# Enter credentials at prompts
# Credentials stored securely, never on disk in plain text
```

**Benefits**:
- ✅ Credentials encrypted by OS
- ✅ No .env files needed (optional, for teams only)
- ✅ Per-machine security
- ✅ Standard approach (works on Mac, Linux, Windows)

### Solution 3: Docker Secrets

#### Use Docker Compose Secrets

```yaml
# docker-compose.yml
version: '3.8'

services:
  fetch-trello:
    image: python:3.10
    command: python scripts/fetch-trello-task.py
    environment:
      TRELLO_API_KEY_FILE: /run/secrets/trello_api_key
      TRELLO_TOKEN_FILE: /run/secrets/trello_token
      TRELLO_BOARD_ID_FILE: /run/secrets/trello_board_id
    secrets:
      - trello_api_key
      - trello_token
      - trello_board_id

secrets:
  trello_api_key:
    external: true  # Set via: docker secret create trello_api_key ...
  trello_token:
    external: true
  trello_board_id:
    external: true
```

**Setup Secrets**:

```bash
# Create secrets (one-time)
echo "abc123..." | docker secret create trello_api_key -
echo "xyz789..." | docker secret create trello_token -
echo "board123" | docker secret create trello_board_id -

# Run compose (secrets injected)
docker compose up
```

### Solution 4: Cloud Secret Management

#### AWS Secrets Manager

```python
#!/usr/bin/env python3
import boto3
import json

def get_credentials_from_aws():
    """Fetch Trello credentials from AWS Secrets Manager"""
    client = boto3.client("secretsmanager", region_name="us-east-1")
    
    try:
        response = client.get_secret_value(SecretId="prod/trello-credentials")
        secret = json.loads(response["SecretString"])
        
        return (
            secret["TRELLO_API_KEY"],
            secret["TRELLO_TOKEN"],
            secret["TRELLO_BOARD_ID"]
        )
    except Exception as e:
        print(f"Error fetching from AWS Secrets Manager: {e}")
        return None, None, None
```

**Store Secret**:

```bash
aws secretsmanager create-secret \
  --name prod/trello-credentials \
  --secret-string '{
    "TRELLO_API_KEY": "abc123...",
    "TRELLO_TOKEN": "xyz789...",
    "TRELLO_BOARD_ID": "board123"
  }'
```

#### Google Secret Manager

```python
def get_credentials_from_gcp():
    """Fetch Trello credentials from Google Secret Manager"""
    from google.cloud import secretmanager
    
    client = secretmanager.SecretManagerServiceClient()
    project_id = "my-project"
    
    def access_secret(secret_id, version_id="latest"):
        name = f"projects/{project_id}/secrets/{secret_id}/versions/{version_id}"
        response = client.access_secret_version(request={"name": name})
        return response.payload.data.decode("UTF-8")
    
    return (
        access_secret("trello-api-key"),
        access_secret("trello-token"),
        access_secret("trello-board-id")
    )
```

### Recommended Approach by Use Case

| Scenario | Solution | Why |
|---|---|---|
| **Solo developer, local machine** | OS Keyring + `.env.local` | Easy, secure, no external services |
| **Team, GitHub repo** | GitHub Actions Secrets + CI/CD workflow | Centralized, auditable, no local storage |
| **Team, self-hosted infrastructure** | Docker Secrets or AWS/GCP Secret Manager | Enterprise-grade, encrypted at rest |
| **CI/CD pipeline** | Environment variable secrets in CI tool | No local dev machines needed |
| **Hybrid (dev + CI)** | Keyring for local dev, GitHub Secrets for CI | Best of both worlds |

---

## Implementation Checklist

### For MCP Integration:

- [ ] Install MCP SDK: `pip install anthropic-sdk`
- [ ] Create `scripts/mcp_trello_server.py`
- [ ] Configure `.claude/settings.json` with MCP server
- [ ] Test: `claude` → Claude can call Trello tools
- [ ] Update documentation with MCP commands

### For Secure Credentials (choose one):

**Option A: GitHub Secrets + CI/CD**
- [ ] Add GitHub secrets: TRELLO_API_KEY, TRELLO_TOKEN, TRELLO_BOARD_ID
- [ ] Create `.github/workflows/sync-tasks.yml`
- [ ] Remove `.env` from repo (already in `.gitignore`)
- [ ] Document for team: credentials managed by GitHub

**Option B: OS Keyring**
- [ ] Install keyring: `pip install keyring`
- [ ] Create `scripts/store-credentials.py`
- [ ] Run: `python scripts/store-credentials.py` (one time)
- [ ] Delete `.env` file after storing in keyring
- [ ] Update `.env.local` in `.gitignore`

**Option C: Docker Secrets**
- [ ] Create docker secrets for API credentials
- [ ] Update `docker-compose.yml` to use secrets
- [ ] Document secret creation process

---

## Security Best Practices

✅ **Do**:
- Use environment variables or secret managers for credentials
- Rotate API tokens regularly (quarterly minimum)
- Use separate tokens for development vs. production
- Log which developer/service accessed credentials
- Use `.env.local` (git-ignored) only as fallback

❌ **Don't**:
- Commit `.env` files with real credentials
- Share credentials in Slack, email, or comments
- Use same token across all environments
- Store credentials in code comments
- Use generic/shared Trello accounts

---

## Testing Credential Retrieval

```bash
# Test environment variable
export TRELLO_API_KEY=test_key
python scripts/fetch-trello-task.py

# Test keyring (after storing)
unset TRELLO_API_KEY  # Clear env var
python scripts/fetch-trello-task.py  # Should use keyring

# Test GitHub Actions (dry run)
gh workflow run sync-tasks.yml --ref main
```

---

## References

- [MCP Spec](https://modelcontextprotocol.io/)
- [GitHub Actions Secrets](https://docs.github.com/en/actions/security-guides/encrypted-secrets)
- [Python Keyring](https://keyring.readthedocs.io/)
- [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/)
- [Google Secret Manager](https://cloud.google.com/secret-manager)
- [Docker Secrets](https://docs.docker.com/engine/swarm/secrets/)
