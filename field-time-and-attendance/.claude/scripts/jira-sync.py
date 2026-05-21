#!/usr/bin/env python3
"""
JIRA Sync - Bidirectional sync between sprint-status.yaml and JIRA board.

Populates a JIRA project with stories from sprint-status.yaml and syncs status changes
back to the YAML file.

Setup:
1. Get JIRA API token from your JIRA instance settings
2. Set JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY env vars
3. Run: python3 jira-sync.py --sync-to-jira  (initial populate)
4. Run: python3 jira-sync.py --sync-from-jira (pull JIRA changes back to YAML)
5. Schedule with: /schedule "*/15 * * * *" "python3 jira-sync.py --sync"
"""

import os
import re
import sys
import yaml
import argparse
from pathlib import Path
import requests
from typing import List, Optional, Dict, Tuple
import json
from base64 import b64encode

# ============================================================================
# CONFIGURATION
# ============================================================================

# JIRA API credentials (set via environment variables)
JIRA_BASE_URL = os.getenv("JIRA_BASE_URL", "").rstrip("/")
JIRA_EMAIL = os.getenv("JIRA_EMAIL", "")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN", "")
JIRA_PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY", "")

# Path to sprint-status.yaml (resolve from project root)
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
SPRINT_STATUS_FILE = PROJECT_ROOT / "_bmad-output" / "implementation-artifacts" / "sprint-status.yaml"
STORIES_DIR = PROJECT_ROOT / "_bmad-output" / "implementation-artifacts"

# JIRA API endpoints (v3 for search, v2 for issue operations)
JIRA_API_URL_V3 = f"{JIRA_BASE_URL}/rest/api/3"
JIRA_API_URL_V2 = f"{JIRA_BASE_URL}/rest/api/2"

# Status mapping: sprint-status.yaml status → JIRA status
STATUS_TO_JIRA = {
    "backlog": "Backlog",
    "ready-for-dev": "To Do",
    "in-progress": "In Progress",
    "review": "In Review",
    "done": "Done",
    "optional": "Backlog",  # Optional goes to Backlog, will be tagged
}

# Complexity to Priority mapping
COMPLEXITY_TO_PRIORITY = {
    "low": "Lowest",
    "medium": "Medium",
    "medium-high": "High",
    "high": "High",
    "very-high": "Highest",
}

# Story points custom field (JIRA Cloud default; override via env var)
STORY_POINTS_FIELD = os.getenv("JIRA_STORY_POINTS_FIELD", "customfield_10016")

# Reverse mapping for syncing back
JIRA_TO_STATUS = {
    "Backlog": "backlog",
    "To Do": "ready-for-dev",
    "In Progress": "in-progress",
    "In Review": "review",
    "Done": "done",
}

# ============================================================================
# HELPERS
# ============================================================================

def format_subtask_description(subtask_items: List[str]) -> str:
    """Format a list of subtask bullet strings into JIRA wiki markup."""
    if not subtask_items:
        return ""
    lines = ["h4. Sub-tasks", ""]
    for item in subtask_items:
        item = re.sub(r'`([^`]+)`', r'{{\1}}', item)
        item = re.sub(r'\*\*(.+?)\*\*', r'*\1*', item)
        lines.append(f"* {item}")
    return "\n".join(lines)


def format_description_for_jira(markdown_content: str) -> str:
    """Convert story markdown to JIRA wiki markup."""
    lines = markdown_content.split('\n')
    result = []
    frontmatter_count = 0
    in_frontmatter = False

    for line in lines:
        if line.strip() == '---' and frontmatter_count < 2:
            frontmatter_count += 1
            if frontmatter_count == 1:
                result.append('{panel:title=Story Metadata|borderStyle=solid|borderColor=#CCCCCC|titleBGColor=#F7F7F7|bgColor=#FFFFFF}')
                in_frontmatter = True
            else:
                result.append('{panel}')
                in_frontmatter = False
            continue

        if in_frontmatter:
            result.append(line)
            continue

        if line.strip() == '---':
            result.append('----')
            continue

        if line.startswith('### '):
            result.append(f'h3. {line[4:]}')
        elif line.startswith('## '):
            result.append(f'h2. {line[3:]}')
        elif line.startswith('# '):
            result.append(f'h1. {line[2:]}')
        elif re.match(r'^\d+\. ', line.strip()):
            result.append(f'# {re.sub(r"^[0-9]+[.] ", "", line.strip())}')
        elif line.strip().startswith('- [ ]'):
            result.append(f'* ( ) {line.strip()[5:].strip()}')
        elif line.strip().startswith('- [x]') or line.strip().startswith('- [X]'):
            result.append(f'* (/) {line.strip()[5:].strip()}')
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            result.append(f'* {line.strip()[2:]}')
        else:
            line = re.sub(r'\*\*(.+?)\*\*', r'*\1*', line)
            line = re.sub(r'`([^`]+)`', r'{{\1}}', line)
            result.append(line)

    return '\n'.join(result)


# ============================================================================
# JIRA API WRAPPER
# ============================================================================

class JiraAPI:
    """Wrapper for JIRA API calls."""

    def __init__(self, base_url: str, email: str, api_token: str, project_key: str):
        if not all([base_url, email, api_token, project_key]):
            raise ValueError(
                "JIRA credentials required: JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY"
            )
        self.base_url = base_url.rstrip("/")
        self.email = email
        self.api_token = api_token
        self.project_key = project_key
        self.api_url_v3 = f"{self.base_url}/rest/api/3"
        self.api_url_v2 = f"{self.base_url}/rest/api/2"
        self.session = requests.Session()

    def _get_auth_header(self) -> dict:
        """Create basic auth header."""
        credentials = b64encode(f"{self.email}:{self.api_token}".encode()).decode()
        return {"Authorization": f"Basic {credentials}"}

    def _request(self, method: str, endpoint: str, api_version: str = "v3", **kwargs) -> dict:
        """Make authenticated JIRA API request."""
        if api_version == "agile":
            api_url = f"{self.base_url}/rest/agile/1.0"
        elif api_version == "v3":
            api_url = self.api_url_v3
        else:
            api_url = self.api_url_v2
        url = f"{api_url}{endpoint}"
        headers = kwargs.pop("headers", {})
        headers.update(self._get_auth_header())
        headers.setdefault("Content-Type", "application/json")

        resp = self.session.request(method, url, headers=headers, **kwargs)

        if resp.status_code >= 400:
            try:
                error_detail = resp.json()
                print(f"❌ JIRA API error ({resp.status_code}): {json.dumps(error_detail, indent=2)}")
            except:
                print(f"❌ JIRA API error ({resp.status_code}): {resp.text}")
            resp.raise_for_status()

        # Some endpoints (DELETE) return no content
        if not resp.text or resp.status_code == 204:
            return {}
        return resp.json()

    def get_project(self) -> dict:
        """Verify project exists by searching for issues in it."""
        result = self._request("GET", f"/search/jql?jql=project={self.project_key}&maxResults=1")
        if "issues" in result:
            return {"key": self.project_key, "name": self.project_key}
        raise ValueError(f"Project {self.project_key} not found or not accessible")

    def get_issues(self) -> List[dict]:
        """Get all issues in the project using cursor-based pagination."""
        issues = []
        max_results = 50
        base = f"/search/jql?jql=project={self.project_key}&maxResults={max_results}&fields=key,summary,status,issuetype,subtasks"
        url = base

        while True:
            result = self._request("GET", url)
            batch = result.get("issues", [])
            issues.extend(batch)

            if result.get("isLast", True):
                break

            next_token = result.get("nextPageToken")
            if not next_token:
                break

            url = f"{base}&nextPageToken={next_token}"

        return issues

    def get_issue_by_summary(self, summary: str) -> Optional[dict]:
        """Find issue by summary (story ID)."""
        issues = self.get_issues()
        for issue in issues:
            if issue["fields"]["summary"].startswith(summary.split()[0]):
                return issue
        return None

    def create_issue(self, summary: str, description: str = "", issue_type: str = "Task",
                    priority: str = None, story_points: int = None, epic_key: str = None,
                    labels: List[str] = None) -> dict:
        """Create a new issue using v2 API with optional fields."""
        payload = {
            "fields": {
                "project": {"key": self.project_key},
                "summary": summary,
                "issuetype": {"name": issue_type}
            }
        }
        if description:
            payload["fields"]["description"] = format_description_for_jira(description)
        if priority:
            payload["fields"]["priority"] = {"name": priority}
        if story_points is not None and story_points > 0:
            payload["fields"][STORY_POINTS_FIELD] = float(story_points)
        if labels:
            payload["fields"]["labels"] = labels
        if epic_key and issue_type != "Epic":
            payload["fields"]["parent"] = {"key": epic_key}

        return self._request("POST", "/issue", api_version="v2", json=payload)

    def update_issue(self, issue_key: str, fields: dict) -> dict:
        """Update an issue using v2 API."""
        payload = {"fields": fields}
        return self._request("PUT", f"/issue/{issue_key}", api_version="v2", json=payload)

    def get_issue_transitions(self, issue_key: str) -> List[dict]:
        """Get available transitions for an issue using v2 API."""
        result = self._request("GET", f"/issue/{issue_key}/transitions", api_version="v2")
        return result.get("transitions", [])

    def delete_issue(self, issue_key: str) -> bool:
        """Delete an issue using v2 API."""
        try:
            self._request("DELETE", f"/issue/{issue_key}", api_version="v2")
            return True
        except:
            return False

    def create_subtask(self, parent_key: str, summary: str, description: str = "") -> dict:
        """Create a subtask linked to a parent issue (tries JIRA Cloud and Server type names)."""
        for type_name in ["Subtask", "Sub-task", "subtask"]:
            payload = {
                "fields": {
                    "project": {"key": self.project_key},
                    "summary": summary,
                    "issuetype": {"name": type_name},
                    "parent": {"key": parent_key}
                }
            }
            if description:
                payload["fields"]["description"] = description
            try:
                return self._request("POST", "/issue", api_version="v2", json=payload)
            except requests.HTTPError:
                continue
        raise Exception("Could not create subtask: no valid issue type found")

    def transition_issue(self, issue_key: str, status: str) -> dict:
        """Transition an issue to a new status using v2 API."""
        transitions = self.get_issue_transitions(issue_key)

        # Find transition to target status
        target_transition = None
        for transition in transitions:
            if transition["to"]["name"] == status:
                target_transition = transition
                break

        if not target_transition:
            print(f"⚠️  No transition to '{status}' available for {issue_key}")
            return {}

        payload = {
            "transition": {"id": target_transition["id"]}
        }
        return self._request("POST", f"/issue/{issue_key}/transitions", api_version="v2", json=payload)

    def get_custom_fields(self) -> dict:
        """Get all custom fields for the project."""
        return self._request("GET", "/fields")

    def get_board_id(self) -> int:
        """Get the first board ID for the project."""
        try:
            result = self._request("GET", f"/board?projectKeyOrId={self.project_key}", api_version="agile")
            boards = result.get("values", [])
            if boards:
                return boards[0].get("id")
        except:
            pass
        return None

    def get_sprints(self) -> List[dict]:
        """Get all sprints for the project (Agile API)."""
        try:
            board_id = self.get_board_id()
            if not board_id:
                return []

            sprints_result = self._request("GET", f"/board/{board_id}/sprint", api_version="agile")
            return sprints_result.get("values", [])
        except:
            return []

    def create_sprint(self, name: str) -> dict:
        """Create a new sprint (Agile API)."""
        try:
            board_id = self.get_board_id()
            if not board_id:
                return {}

            payload = {
                "name": name,
                "originBoardId": board_id
            }
            return self._request("POST", "/sprint", api_version="agile", json=payload)
        except Exception as e:
            print(f"    Error creating sprint: {e}")
            return {}

    def delete_sprint(self, sprint_id: int) -> bool:
        """Delete a future (not-started) sprint. Cannot delete active or closed sprints."""
        try:
            self._request("DELETE", f"/sprint/{sprint_id}", api_version="agile")
            return True
        except Exception as e:
            print(f"    ⚠️  Could not delete sprint {sprint_id}: {str(e)[:60]}")
            return False

    def move_issue_to_sprint(self, issue_key: str, sprint_id: int) -> dict:
        """Move an issue to a sprint (Agile API)."""
        payload = {"issues": [issue_key]}
        try:
            return self._request("POST", f"/sprint/{sprint_id}/issue", api_version="agile", json=payload)
        except Exception as e:
            print(f"    ⚠️  Sprint assignment failed for {issue_key}: {str(e)[:80]}")
            return {}

    def activate_sprint(self, sprint_id: int) -> dict:
        """Activate a sprint (start it). JIRA requires name, startDate, and state in the PUT payload."""
        from datetime import datetime, timedelta, timezone
        try:
            sprint_info = self._request("GET", f"/sprint/{sprint_id}", api_version="agile")
            current_state = sprint_info.get("state", "")
            if current_state == "active":
                return {"alreadyActive": True, "name": sprint_info.get("name")}
            now = datetime.now(timezone.utc)
            end = now + timedelta(days=14)
            payload = {
                "name": sprint_info.get("name", f"Sprint {sprint_id}"),
                "state": "active",
                "startDate": now.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                "endDate": end.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            }
            return self._request("PUT", f"/sprint/{sprint_id}", api_version="agile", json=payload)
        except Exception as e:
            print(f"    ⚠️  Sprint activation failed: {str(e)[:80]}")
            return {}

    def get_project_statuses(self) -> List[dict]:
        """Get all statuses available in the project."""
        result = self._request("GET", f"/project/{self.project_key}/statuses", api_version="v2")
        statuses = []
        for issue_type in result:
            statuses.extend(issue_type.get("statuses", []))
        return statuses

    def create_issue_link(self, inward_key: str, outward_key: str, link_type: str = "Blocks") -> dict:
        """Create a 'Blocks' link: inward_key blocks outward_key."""
        payload = {
            "type": {"name": link_type},
            "inwardIssue": {"key": inward_key},
            "outwardIssue": {"key": outward_key}
        }
        try:
            return self._request("POST", "/issueLink", api_version="v2", json=payload)
        except Exception as e:
            print(f"    ⚠️  Could not link {inward_key} → {outward_key}: {str(e)[:60]}")
            return {}

# ============================================================================
# STORY LOADER
# ============================================================================

class StoryLoader:
    """Load stories from YAML and markdown files."""

    def __init__(self, sprint_status_file: Path, stories_dir: Path):
        self.sprint_status_file = sprint_status_file
        self.stories_dir = stories_dir

    def load_sprint_status(self) -> dict:
        """Load sprint-status.yaml."""
        if not self.sprint_status_file.exists():
            print(f"❌ sprint-status.yaml not found at {self.sprint_status_file}")
            sys.exit(1)

        with open(self.sprint_status_file) as f:
            return yaml.safe_load(f) or {}

    def get_story_details(self, story_id: str) -> Tuple[str, str]:
        """Get story file and extract full description."""
        # Find story file matching this ID
        for story_file in self.stories_dir.glob(f"{story_id}*.md"):
            with open(story_file) as f:
                content = f.read()
                return str(story_file), content  # Return full content

        return "", ""

    def get_story_metadata(self, story_id: str) -> dict:
        """Extract metadata from sprint-status.yaml for a story."""
        sprint = self.load_sprint_status()

        # Search in all sprints
        for sprint_key in ['sprint_0', 'sprint_1', 'sprint_2']:
            if sprint_key not in sprint:
                continue

            if story_id in sprint[sprint_key]:
                return sprint[sprint_key][story_id]

        return {}

    def get_tasks_with_subtasks(self, story_id: str) -> List[Tuple[str, List[str], bool]]:
        """Extract tasks and their sub-items from the '## Tasks / Subtasks' section.

        Returns a list of (task_title, [subtask_text, ...], is_complete) tuples.
        Top-level '- [ ]' / '- [x]' lines become subtask summaries.
        Indented '  - [ ]' lines become the description bullet points.
        """
        _, content = self.get_story_details(story_id)
        if not content:
            return []

        tasks: List[Tuple[str, List[str], bool]] = []
        in_section = False
        current_title: Optional[str] = None
        current_bullets: List[str] = []
        current_complete: bool = False

        for line in content.split('\n'):
            if re.match(r'^## Tasks', line):
                in_section = True
                continue

            if in_section:
                if line.startswith('## '):
                    break

                # Top-level task — no leading whitespace before "- [ ]" or "- [x]"
                if re.match(r'^- \[[ xX]\]', line):
                    if current_title is not None:
                        tasks.append((current_title, current_bullets, current_complete))
                    current_complete = bool(re.match(r'^- \[[xX]\]', line))
                    text = line[5:].strip()
                    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)   # strip bold
                    text = re.sub(r'`([^`]+)`', r'\1', text)        # strip backticks
                    current_title = text
                    current_bullets = []

                # Indented subtask — one or more leading spaces/tabs before "- [ ]"
                elif re.match(r'^\s+- \[[ xX]\]', line):
                    text = re.sub(r'^\s+- \[[ xX]\]\s*', '', line).strip()
                    if text:
                        current_bullets.append(text)

        if current_title is not None:
            tasks.append((current_title, current_bullets, current_complete))

        return tasks

    def get_all_stories(self) -> dict:
        """Get all stories organized by status."""
        sprint = self.load_sprint_status()
        stories = {}

        for status, items in sprint.items():
            if not isinstance(items, list):
                continue
            stories[status] = items

        return stories

# ============================================================================
# SYNC LOGIC
# ============================================================================

def sync_to_jira(jira_api: JiraAPI, story_loader: StoryLoader):
    """Sync stories from YAML to JIRA with full metadata."""
    print("\n🔄 Syncing stories to JIRA...")

    try:
        project = jira_api.get_project()
        print(f"✅ Connected to project: {project['name']} ({project['key']})")
    except Exception as e:
        print(f"❌ Failed to connect to project: {e}")
        sys.exit(1)

    # Validate that required statuses exist in the project workflow
    try:
        project_status_names = {s["name"] for s in jira_api.get_project_statuses()}
        required_statuses = [v for v in STATUS_TO_JIRA.values() if v != "Backlog"]
        missing_statuses = [s for s in required_statuses if s not in project_status_names]
        if missing_statuses:
            print(f"\n⚠️  Missing board statuses — stories with these statuses won't transition correctly.")
            for s in missing_statuses:
                print(f"   • '{s}' — add via: Project Settings → Board → Add column")
        else:
            print(f"✅ All required statuses present: {sorted(project_status_names)}")
    except Exception:
        pass

    # Create sprints in correct order (0 → 1 → 2).
    # JIRA displays future sprints in creation order (by ID), so Sprint 0 must have
    # the lowest ID. If sprints exist out of order, delete future ones and recreate.
    print(f"\n📋 Setting up Sprints (ordered 0 → 1 → 2)...")
    sprint_ids = {}
    sprint_data_yaml = story_loader.load_sprint_status()

    existing_sprints = jira_api.get_sprints()
    existing_sprint_by_name = {s["name"]: s for s in existing_sprints}
    sprint_jira_names = [f"{jira_api.project_key} Sprint {i}" for i in range(3)]

    # Check if all three exist and are in correct ID order
    existing_ordered = [existing_sprint_by_name.get(n) for n in sprint_jira_names]
    all_exist = all(s is not None for s in existing_ordered)
    in_order = all_exist and (
        existing_ordered[0]["id"] < existing_ordered[1]["id"] < existing_ordered[2]["id"]
    )

    if all_exist and not in_order:
        print(f"  ⚠️  Sprints exist but are out of ID order — fixing...")
        for sprint_obj in existing_ordered:
            if sprint_obj and sprint_obj.get("state") == "future":
                if jira_api.delete_sprint(sprint_obj["id"]):
                    print(f"  🗑  Deleted {sprint_obj['name']} (ID: {sprint_obj['id']})")
        # Refresh after deletion
        existing_sprints = jira_api.get_sprints()
        existing_sprint_by_name = {s["name"]: s for s in existing_sprints}

    # Create any missing sprints in order 0 → 1 → 2
    for i, sprint_jira_name in enumerate(sprint_jira_names):
        sprint_key = f"sprint_{i}"
        sprint_obj = existing_sprint_by_name.get(sprint_jira_name)
        if sprint_obj:
            sprint_ids[sprint_key] = sprint_obj["id"]
            print(f"  ⊙ Found {sprint_jira_name} (ID: {sprint_obj['id']}, state: {sprint_obj['state']})")
        else:
            sprint_result = jira_api.create_sprint(sprint_jira_name)
            if sprint_result.get("id"):
                sprint_ids[sprint_key] = sprint_result["id"]
                print(f"  ✅ Created {sprint_jira_name} (ID: {sprint_result['id']})")
            else:
                print(f"  ⚠️  Could not create {sprint_jira_name}")

    existing_issues = jira_api.get_issues()
    existing_by_key = {issue["key"]: issue for issue in existing_issues}
    epic_keys = {}  # Map epic ID to JIRA key
    story_jira_keys = {}  # Map story_id (yaml key) to JIRA issue key

    created = 0
    updated = 0
    skipped = 0

    # Load all sprints to find stories
    all_stories = {}  # Flatten sprints into single dict
    story_to_sprint = {}  # Track which sprint each story belongs to

    for sprint_key in ['sprint_0', 'sprint_1', 'sprint_2']:
        if sprint_key in sprint_data_yaml:
            all_stories.update(sprint_data_yaml[sprint_key])
            for story_id in sprint_data_yaml[sprint_key].keys():
                story_to_sprint[story_id] = sprint_key

    # Phase 1: Create/Update Epics
    print(f"\n📋 Creating Epics...")
    for story_id, story_data in all_stories.items():
        if not story_id.startswith("epic-"):
            continue

        metadata = story_data if isinstance(story_data, dict) else {}

        # Check if already exists — match by summary (epics are created with summary=story_id.upper())
        existing = None
        for issue in existing_issues:
            summary = issue["fields"].get("summary", "")
            issuetype = issue["fields"].get("issuetype", {}).get("name", "")
            if summary.upper() == story_id.upper() and issuetype == "Epic":
                existing = issue
                break

        try:
            if existing:
                print(f"  ⊙ Epic exists: {existing['key']} ({story_id})")
                epic_keys[story_id] = existing["key"]
                skipped += 1
            else:
                result = jira_api.create_issue(
                    summary=story_id.upper(),
                    description="",
                    issue_type="Epic"
                )
                epic_key = result.get("key", "unknown")
                epic_keys[story_id] = epic_key
                print(f"  ✅ Created Epic {epic_key}: {story_id}")
                created += 1
        except Exception as e:
            print(f"  ❌ Error creating epic {story_id}: {e}")
            continue

    # Phase 2: Create/Update Stories (non-epics)
    print(f"\n📋 Creating Stories...")
    for story_id, story_data in all_stories.items():
        if story_id.startswith("epic"):
            continue

        metadata = story_data if isinstance(story_data, dict) else {}

        # Load description from file
        _, description = story_loader.get_story_details(story_id)

        # Extract metadata
        status = metadata.get("status", "backlog")
        complexity = metadata.get("complexity", "medium")
        points = metadata.get("points", 0)
        epic_id = metadata.get("epic")
        dependencies = metadata.get("dependencies", [])

        # Map to JIRA fields
        priority = COMPLEXITY_TO_PRIORITY.get(complexity, "Medium")
        target_status = STATUS_TO_JIRA.get(status, "Backlog")
        epic_key = epic_keys.get(f"epic-{epic_id}") if epic_id is not None else None
        labels = [f"complexity-{complexity}"] if complexity else []

        # Check if already exists
        existing = None
        for issue in existing_issues:
            if issue["fields"]["summary"].startswith(story_id):
                existing = issue
                break

        try:
            if existing:
                story_jira_keys[story_id] = existing["key"]
                # Update status if needed
                current_status = existing["fields"]["status"]["name"]
                if current_status != target_status:
                    jira_api.transition_issue(existing["key"], target_status)
                    updated += 1

                # Always ensure sprint assignment for existing issues
                sprint_key_for_story = story_to_sprint.get(story_id)
                if sprint_key_for_story and sprint_key_for_story in sprint_ids:
                    sprint_id_val = sprint_ids[sprint_key_for_story]
                    jira_api.move_issue_to_sprint(existing["key"], sprint_id_val)
                    print(f"  ✅ Assigned {existing['key']}: {story_id} → Sprint {sprint_key_for_story}")
                else:
                    print(f"  ⊙ Skipped {existing['key']}: {story_id} (already {target_status})")
                    skipped += 1

                # Sync subtask statuses (create missing ones, update existing)
                existing_subtasks = existing["fields"].get("subtasks", [])
                tasks = story_loader.get_tasks_with_subtasks(story_id)
                existing_by_summary = {s["fields"]["summary"]: s for s in existing_subtasks}

                for task_title, sub_items, is_complete in tasks:
                    target_status = "Done" if is_complete else "To Do"
                    existing_subtask = existing_by_summary.get(task_title)
                    if existing_subtask:
                        current = existing_subtask["fields"]["status"]["name"]
                        if current != target_status:
                            jira_api.transition_issue(existing_subtask["key"], target_status)
                            print(f"      └─ ✅ Subtask {existing_subtask['key']} {current} → {target_status}: {task_title[:50]}")
                    else:
                        try:
                            desc = format_subtask_description(sub_items)
                            subtask_result = jira_api.create_subtask(existing["key"], task_title, desc)
                            subtask_key = subtask_result.get("key")
                            if subtask_key:
                                if is_complete:
                                    jira_api.transition_issue(subtask_key, "Done")
                                print(f"      └─ ✅ Subtask {subtask_key} ({target_status}): {task_title[:50]}")
                        except Exception as e:
                            print(f"      └─ ⚠️  Could not create subtask: {str(e)[:50]}")
            else:
                # Create new issue with full metadata
                result = jira_api.create_issue(
                    summary=story_id,
                    description=description,
                    issue_type="Story",
                    priority=priority,
                    story_points=points,
                    epic_key=epic_key,
                    labels=labels
                )
                issue_key = result.get("key", "unknown")
                story_jira_keys[story_id] = issue_key

                # Transition to target status if needed
                if target_status != "Backlog":
                    jira_api.transition_issue(issue_key, target_status)

                # Assign to sprint if applicable
                sprint_key_for_story = story_to_sprint.get(story_id)
                if sprint_key_for_story and sprint_key_for_story in sprint_ids:
                    sprint_id_val = sprint_ids[sprint_key_for_story]
                    jira_api.move_issue_to_sprint(issue_key, sprint_id_val)
                    print(f"  ✅ Created {issue_key}: {story_id} ({priority}, {points}pts) → {target_status} [Sprint {sprint_key_for_story}]")
                else:
                    print(f"  ✅ Created {issue_key}: {story_id} ({priority}, {points}pts) → {target_status}")

                # Create subtasks from Tasks / Subtasks section
                tasks = story_loader.get_tasks_with_subtasks(story_id)
                if tasks:
                    for task_title, sub_items, is_complete in tasks:
                        try:
                            desc = format_subtask_description(sub_items)
                            subtask_result = jira_api.create_subtask(issue_key, task_title, desc)
                            subtask_key = subtask_result.get("key")
                            if subtask_key:
                                target_status = "Done" if is_complete else "To Do"
                                if is_complete:
                                    jira_api.transition_issue(subtask_key, "Done")
                                print(f"      └─ ✅ Subtask {subtask_key} ({target_status}): {task_title[:50]}")
                        except Exception as e:
                            print(f"      └─ ⚠️  Could not create subtask: {str(e)[:50]}")

                created += 1

        except Exception as e:
            print(f"  ❌ Error syncing {story_id}: {e}")
            continue

    # Phase 3: Create dependency links (Linked work items)
    print(f"\n🔗 Creating dependency links...")
    for story_id, story_data in all_stories.items():
        if story_id.startswith("epic"):
            continue
        metadata = story_data if isinstance(story_data, dict) else {}
        dependencies = metadata.get("dependencies", [])
        if not dependencies:
            continue

        outward_key = story_jira_keys.get(story_id)
        if not outward_key:
            continue

        for dep_id in dependencies:
            # Match full YAML key by prefix (e.g. "0-1" matches "0-1-initialize-...")
            inward_key = None
            for sid, jkey in story_jira_keys.items():
                if sid == dep_id or sid.startswith(f"{dep_id}-"):
                    inward_key = jkey
                    break
            # Also check epic keys
            if not inward_key:
                inward_key = epic_keys.get(dep_id) or epic_keys.get(f"epic-{dep_id}")

            if inward_key:
                jira_api.create_issue_link(inward_key, outward_key, "Blocks")
                print(f"  🔗 {inward_key} ({dep_id}) blocks {outward_key} ({story_id})")
            else:
                print(f"  ⚠️  Dependency not found in JIRA: {dep_id}")

    # Activate the first sprint (Sprint 0 if available, otherwise Sprint 1)
    first_sprint = 'sprint_0' if 'sprint_0' in sprint_ids else 'sprint_1'
    if first_sprint in sprint_ids:
        sprint_id_val = sprint_ids[first_sprint]
        print(f"\n⚡ Activating first sprint: {first_sprint} (ID: {sprint_id_val})...")
        result = jira_api.activate_sprint(sprint_id_val)
        if result.get("alreadyActive"):
            print(f"  ⊙ Sprint already active: {result.get('name')}")
        elif result:
            print(f"  ✅ Sprint started!")
        else:
            print(f"  ⚠️  Sprint activation failed — check JIRA board permissions")

    print(f"\n📊 Sync complete: {created} created, {updated} updated, {skipped} skipped")


def sync_from_jira(jira_api: JiraAPI, story_loader: StoryLoader):
    """Sync status changes from JIRA back to YAML."""
    print("\n🔄 Pulling changes from JIRA...")

    try:
        project = jira_api.get_project()
        print(f"✅ Connected to project: {project['name']} ({project['key']})")
    except Exception as e:
        print(f"❌ Failed to connect to project: {e}")
        sys.exit(1)

    existing_issues = jira_api.get_issues()
    sprint = story_loader.load_sprint_status()

    updated = 0

    # Create reverse mapping (issue key to status)
    issue_status_map = {}
    for issue in existing_issues:
        status = issue["fields"]["status"]["name"]
        sprint_status = JIRA_TO_STATUS.get(status, "backlog")
        summary = issue["fields"]["summary"]

        # Extract story ID from summary
        story_id = summary.split()[0]
        issue_status_map[story_id] = sprint_status

    # Update sprint-status.yaml
    for status_key in list(sprint.keys()):
        if not isinstance(sprint[status_key], list):
            continue

        story_ids = sprint[status_key][:]
        for story_id in story_ids:
            if story_id in issue_status_map:
                new_status = issue_status_map[story_id]
                if new_status != status_key:
                    # Move story to new status
                    sprint[status_key].remove(story_id)
                    if new_status not in sprint:
                        sprint[new_status] = []
                    if story_id not in sprint[new_status]:
                        sprint[new_status].append(story_id)
                    print(f"  ✅ Updated {story_id}: {status_key} → {new_status}")
                    updated += 1

    # Save updated YAML
    with open(story_loader.sprint_status_file, "w") as f:
        yaml.dump(sprint, f, default_flow_style=False)

    print(f"\n📊 Pull complete: {updated} stories updated")


def sync_bidirectional(jira_api: JiraAPI, story_loader: StoryLoader):
    """Bidirectional sync: push to JIRA, then pull changes back."""
    print("\n🔄 Running bidirectional sync...")
    sync_to_jira(jira_api, story_loader)
    sync_from_jira(jira_api, story_loader)
    print("\n✅ Bidirectional sync complete!")


# ============================================================================
# MAIN
# ============================================================================

def main():
    parser = argparse.ArgumentParser(description="Sync sprint stories between YAML and JIRA")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--sync-to-jira", action="store_true", help="Push stories to JIRA")
    group.add_argument("--sync-from-jira", action="store_true", help="Pull changes from JIRA")
    group.add_argument("--sync", action="store_true", help="Bidirectional sync")
    group.add_argument("--cleanup", action="store_true", help="Delete all issues in project (dangerous!)")

    args = parser.parse_args()

    # Validate credentials
    if not all([JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY]):
        print("❌ JIRA credentials not set")
        print("Required env vars:")
        print("  - JIRA_BASE_URL")
        print("  - JIRA_EMAIL")
        print("  - JIRA_API_TOKEN")
        print("  - JIRA_PROJECT_KEY")
        sys.exit(1)

    # Initialize API and loader
    try:
        jira_api = JiraAPI(JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY)
        story_loader = StoryLoader(SPRINT_STATUS_FILE, STORIES_DIR)
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        sys.exit(1)

    # Execute sync command
    try:
        if args.cleanup:
            print("\n⚠️  CLEANUP MODE: Deleting all issues in project...")
            existing_issues = jira_api.get_issues()
            deleted = 0
            for issue in existing_issues:
                if jira_api.delete_issue(issue["key"]):
                    print(f"  ✅ Deleted {issue['key']}")
                    deleted += 1
            print(f"\n📊 Cleanup complete: {deleted} issues deleted")
        elif args.sync_to_jira:
            sync_to_jira(jira_api, story_loader)
        elif args.sync_from_jira:
            sync_from_jira(jira_api, story_loader)
        elif args.sync:
            sync_bidirectional(jira_api, story_loader)
        else:
            sync_to_jira(jira_api, story_loader)
    except Exception as e:
        print(f"❌ Sync failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
