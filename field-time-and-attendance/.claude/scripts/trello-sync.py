#!/usr/bin/env python3
"""
Trello Sync - Bidirectional sync between sprint-status.yaml and Trello board.

Populates a Trello board with stories from sprint-status.yaml and syncs status changes
back to the YAML file.

Setup:
1. Get Trello API key + token from https://trello.com/app-key
2. Set TRELLO_API_KEY and TRELLO_API_TOKEN env vars (or hardcode below)
3. Create a Trello board called "field-time-and-attendance" or update TRELLO_BOARD_NAME
4. Run: python3 trello-sync.py --sync-to-trello  (initial populate)
5. Run: python3 trello-sync.py --sync-from-trello (pull Trello changes back to YAML)
6. Schedule with: /schedule "*/5 * * * *" "python3 trello-sync.py --sync"
"""

import os
import sys
import yaml
import argparse
from pathlib import Path
import requests
from typing import List, Optional, Tuple

# ============================================================================
# CONFIGURATION
# ============================================================================

# Trello API credentials (set via environment variables)
TRELLO_API_KEY = os.getenv("TRELLO_API_KEY", "")
TRELLO_API_TOKEN = os.getenv("TRELLO_API_TOKEN", "")

# Trello board name (script will find or create this board)
TRELLO_BOARD_NAME = "field-time-and-attendance"

# Path to sprint-status.yaml (resolve from project root)
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
SPRINT_STATUS_FILE = PROJECT_ROOT / "_bmad-output" / "implementation-artifacts" / "sprint-status.yaml"

# Trello API endpoints
TRELLO_BASE_URL = "https://api.trello.com/1"

# Status mapping: sprint-status.yaml status → Trello list name
STATUS_TO_LIST = {
    "backlog": "📋 Backlog",
    "ready-for-dev": "🟡 Ready for Dev",
    "in-progress": "🔵 In Progress",
    "review": "🟣 Review",
    "done": "✅ Done",
    "optional": "⭐ Optional",
}

# Reverse mapping for syncing back
LIST_TO_STATUS = {v: k for k, v in STATUS_TO_LIST.items()}

# ============================================================================
# TRELLO API WRAPPER
# ============================================================================

class TrelloAPI:
    """Wrapper for Trello API calls."""

    def __init__(self, api_key: str, api_token: str):
        if not api_key or not api_token:
            raise ValueError(
                "Trello API key and token required. Set TRELLO_API_KEY and TRELLO_API_TOKEN env vars."
            )
        self.api_key = api_key
        self.api_token = api_token
        self.session = requests.Session()

    def _request(self, method: str, endpoint: str, **kwargs) -> dict:
        """Make authenticated Trello API request."""
        url = f"{TRELLO_BASE_URL}{endpoint}"
        kwargs.setdefault("params", {})
        kwargs["params"]["key"] = self.api_key
        kwargs["params"]["token"] = self.api_token

        resp = self.session.request(method, url, **kwargs)
        resp.raise_for_status()
        return resp.json() if resp.text else {}

    def get_boards(self) -> List[dict]:
        """Get all boards for the authenticated user."""
        return self._request("GET", "/members/me/boards")

    def get_board_by_name(self, name: str) -> Optional[dict]:
        """Find board by name."""
        boards = self.get_boards()
        return next((b for b in boards if b["name"] == name), None)

    def create_board(self, name: str) -> dict:
        """Create a new board."""
        return self._request("POST", "/boards", json={"name": name})

    def get_board_lists(self, board_id: str) -> List[dict]:
        """Get all lists in a board."""
        return self._request("GET", f"/boards/{board_id}/lists")

    def get_list_by_name(self, board_id: str, name: str) -> Optional[dict]:
        """Find list by name in a board."""
        lists = self.get_board_lists(board_id)
        return next((l for l in lists if l["name"] == name), None)

    def create_list(self, board_id: str, name: str) -> dict:
        """Create a new list in a board."""
        return self._request("POST", "/lists", json={"name": name, "idBoard": board_id})

    def get_list_cards(self, list_id: str) -> List[dict]:
        """Get all cards in a list."""
        return self._request("GET", f"/lists/{list_id}/cards")

    def get_card(self, card_id: str) -> dict:
        """Get a single card."""
        return self._request("GET", f"/cards/{card_id}")

    def create_card(
        self, list_id: str, name: str, desc: str = "", labels: List[str] = None
    ) -> dict:
        """Create a new card."""
        payload = {"name": name, "idList": list_id, "desc": desc}
        if labels:
            payload["idLabels"] = labels
        return self._request("POST", "/cards", json=payload)

    def update_card(self, card_id: str, **kwargs) -> dict:
        """Update a card."""
        return self._request("PUT", f"/cards/{card_id}", json=kwargs)

    def move_card(self, card_id: str, list_id: str) -> dict:
        """Move card to a different list."""
        return self.update_card(card_id, idList=list_id)

    def get_board_labels(self, board_id: str) -> List[dict]:
        """Get all labels in a board."""
        return self._request("GET", f"/boards/{board_id}/labels")

    def create_label(self, board_id: str, name: str, color: str = "blue") -> dict:
        """Create a new label."""
        return self._request(
            "POST", "/labels", json={"name": name, "idBoard": board_id, "color": color}
        )

    def create_checklist(self, card_id: str, name: str = "Acceptance Criteria") -> dict:
        """Create a checklist on a card."""
        return self._request("POST", f"/cards/{card_id}/checklists", json={"name": name})

    def add_checklist_item(self, checklist_id: str, name: str) -> dict:
        """Add an item to a checklist."""
        return self._request("POST", f"/checklists/{checklist_id}/checkItems", json={"name": name})

    def get_or_create_label(self, board_id: str, label_name: str, color: str = "blue") -> str:
        """Get existing label or create new one, return label ID."""
        labels = self.get_board_labels(board_id)
        for label in labels:
            if label["name"] == label_name:
                return label["id"]
        # Create new label if not found
        new_label = self.create_label(board_id, label_name, color)
        return new_label["id"]

    def add_label_to_card(self, card_id: str, label_id: str) -> dict:
        """Add a label to a card."""
        return self._request("POST", f"/cards/{card_id}/idLabels", params={"value": label_id})

    def create_attachment(self, card_id: str, url: str, name: str = "") -> dict:
        """Create an attachment link on a card."""
        payload = {"url": url}
        if name:
            payload["name"] = name
        return self._request("POST", f"/cards/{card_id}/attachments", json=payload)


# ============================================================================
# YAML HELPERS
# ============================================================================

def load_sprint_status() -> dict:
    """Load sprint-status.yaml."""
    if not SPRINT_STATUS_FILE.exists():
        print(f"❌ {SPRINT_STATUS_FILE} not found")
        sys.exit(1)

    with open(SPRINT_STATUS_FILE, "r") as f:
        return yaml.safe_load(f)


def save_sprint_status(data: dict):
    """Save updated sprint-status.yaml."""
    with open(SPRINT_STATUS_FILE, "w") as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False)
    print(f"✅ Updated {SPRINT_STATUS_FILE}")


def load_story_details(story_key: str) -> Optional[dict]:
    """Load full story details from markdown file."""
    # Find story file matching this key
    impl_dir = SPRINT_STATUS_FILE.parent
    story_file = impl_dir / f"{story_key}.md"

    if not story_file.exists():
        return None

    try:
        with open(story_file, "r") as f:
            content = f.read()

        # Extract sections using simple parsing
        details = {
            "file_path": str(story_file.relative_to(SPRINT_STATUS_FILE.parent.parent)),
            "full_content": content,
        }

        # Extract front matter (YAML between ---)
        if content.startswith("---"):
            end_front = content.find("---", 3)
            if end_front != -1:
                front_matter = content[3:end_front].strip()
                for line in front_matter.split('\n'):
                    if ': ' in line:
                        key, value = line.split(': ', 1)
                        key = key.strip().lower()
                        value = value.strip('"').strip("'")
                        if key == "epictitle":
                            details["epic_title"] = value
                        elif key == "epicid":
                            details["epic_id"] = value

        # Extract title (first # heading)
        lines = content.split('\n')
        for line in lines:
            if line.startswith('# '):
                details["title"] = line.replace('# ', '').strip()
                break

        # Extract priority from metadata line (e.g., "**Priority:** Critical")
        for line in lines[:30]:  # Check first 30 lines
            if "priority:" in line.lower():
                priority = line.split(":", 1)[1].strip()
                priority = priority.replace("**", "").strip()
                details["priority"] = priority
                break

        # Extract story statement
        if "## Story Statement" in content:
            start = content.find("## Story Statement") + len("## Story Statement")
            end = content.find("---", start)
            if end == -1:
                end = content.find("## ", start + 10)
            statement = content[start:end].strip()
            details["statement"] = statement[:2000]

        # Extract acceptance criteria as list items
        acceptance_criteria = []
        if "## Acceptance Criteria" in content:
            start = content.find("## Acceptance Criteria")
            end = content.find("---", start)
            if end == -1:
                end = content.find("## ", start + 10)
            if end == -1:
                end = len(content)

            ac_section = content[start:end].strip()
            # Parse lines starting with - or * as checklist items
            for line in ac_section.split('\n'):
                line = line.strip()
                if line.startswith('- ') or line.startswith('* '):
                    criteria = line[2:].strip()
                    if criteria and not criteria.startswith('#'):
                        acceptance_criteria.append(criteria[:200])  # Max 200 chars per item

        details["acceptance_criteria"] = acceptance_criteria[:20]  # Max 20 items

        return details
    except Exception as e:
        print(f"⚠️  Error loading story {story_key}: {e}")
        return None


def parse_story_key(key: str) -> Tuple[Optional[str], str]:
    """
    Parse story key to extract epic number.
    Examples:
      epic-0 → (None, "epic-0")
      0-1-user-registration → ("0", "0-1-user-registration")
      epic-0-retrospective → (None, "epic-0-retrospective")
    """
    if key.startswith("epic-"):
        return None, key

    # Extract epic number (first digit before first dash)
    parts = key.split("-")
    if parts[0].isdigit():
        epic_num = parts[0]
        return epic_num, key

    return None, key


# ============================================================================
# SYNC TO TRELLO
# ============================================================================

def sync_to_trello(api: TrelloAPI):
    """Populate Trello board from sprint-status.yaml."""
    print("🔄 Syncing sprint-status.yaml → Trello...")

    # Load sprint status
    sprint_status = load_sprint_status()
    dev_status = sprint_status.get("development_status", {})

    if not dev_status:
        print("❌ No development_status found in sprint-status.yaml")
        return

    # Get or create board
    board = api.get_board_by_name(TRELLO_BOARD_NAME)
    if not board:
        print(f"📋 Creating board: {TRELLO_BOARD_NAME}")
        board = api.create_board(TRELLO_BOARD_NAME)

    board_id = board["id"]
    print(f"✅ Using board: {board['name']} ({board_id})")

    # Create or get lists for each status
    lists_by_status = {}
    for status, list_name in STATUS_TO_LIST.items():
        list_obj = api.get_list_by_name(board_id, list_name)
        if not list_obj:
            print(f"📝 Creating list: {list_name}")
            list_obj = api.create_list(board_id, list_name)
        lists_by_status[status] = list_obj
        print(f"✅ List ready: {list_name}")

    # Get existing cards to avoid duplicates
    existing_cards = {}  # Maps Story ID (from description) to card
    existing_cards_by_name = {}  # Maps card name to card
    epic_cards = {}  # Map epic-N to card ID for linking
    duplicate_cards_to_delete = []  # Track duplicate epic cards to delete

    for status, list_obj in lists_by_status.items():
        for card in api.get_list_cards(list_obj["id"]):
            existing_cards_by_name[card["name"]] = card

            # Extract Story ID from description to match against YAML keys
            if "**Story ID:** " in card["desc"]:
                # Extract the story ID from the description
                start = card["desc"].find("**Story ID:** ") + len("**Story ID:** ")
                end = card["desc"].find("\n", start)
                story_id = card["desc"][start:end].strip()
                existing_cards[story_id] = card
            elif card["name"].startswith("[EPIC]"):
                # Track epic cards by their YAML key - only store first occurrence to avoid duplicates
                epic_num = card["name"].replace("[EPIC] EPIC-", "").lower()
                epic_key = f"epic-{epic_num}"
                if epic_key not in epic_cards:
                    # Store the first copy found
                    epic_cards[epic_key] = card
                else:
                    # Mark duplicate epic card for deletion
                    duplicate_cards_to_delete.append(card)
                    print(f"⚠️  Found duplicate epic: {card['name']} (ID: {card['id']})")
            elif card["name"].startswith("[RETRO]"):
                # Track retrospective cards
                retro_key = card["name"].replace("[RETRO] ", "").lower()
                existing_cards[retro_key] = card

    # Delete duplicate epic cards
    if duplicate_cards_to_delete:
        print(f"\n🗑️  Removing {len(duplicate_cards_to_delete)} duplicate epic cards...")
        for card in duplicate_cards_to_delete:
            try:
                # Archive the card instead of deleting (safer)
                api.update_card(card["id"], closed=True)
                print(f"   ✓ Archived duplicate: {card['name']}")
            except Exception as e:
                print(f"   ⚠️  Failed to archive {card['name']}: {e}")

    # Pre-populate epic cards from existing ones
    epic_titles = {}  # Map epic-N to epic title
    story_to_epic = {}  # Map story key to epic key for attachments
    story_cards = {}  # Map story key to card for attachments

    # Create cards for each story/epic
    cards_created = 0
    cards_updated = 0
    for key, status in sorted(dev_status.items()):
        if status not in lists_by_status:
            print(f"⚠️  Unknown status: {status} (skipping {key})")
            continue

        list_obj = lists_by_status[status]

        # Check if card already exists (for epics, check by epic_key)
        card_exists = False
        existing_card = None
        if key.startswith("epic-"):
            # For epic cards, check epic_cards dict
            card_exists = key in epic_cards
            existing_card = epic_cards.get(key)
        else:
            # For other cards, check by name
            card_exists = key in existing_cards
            existing_card = existing_cards.get(key)

        # Format card name and load story details
        story_details = None
        if key.startswith("epic-"):
            # Epic cards - will update description after all stories are processed
            # For now, create with basic info
            epic_num = key.replace("epic-", "").upper()
            card_name = f"[EPIC] EPIC-{epic_num}"
            desc = f"Epic: Pending title from stories\nStatus: {status}"
        elif "retrospective" in key:
            card_name = f"[RETRO] {key}"
            desc = f"Epic retrospective\nStatus: {status}"
        else:
            # Story cards - load full details from markdown
            story_details = load_story_details(key)

            if story_details:
                # Use extracted title or fallback to key
                card_name = story_details.get("title", key)

                # Track epic title and story-to-epic mapping for later
                if story_details.get("epic_id") and story_details.get("epic_title"):
                    epic_key = f"epic-{story_details['epic_id']}"
                    epic_titles[epic_key] = story_details["epic_title"]
                    story_to_epic[key] = epic_key

                # Build rich card description with story details
                desc_parts = [
                    f"📋 **Story ID:** {key}",
                    f"🔶 **Status:** {status}",
                    "",
                    f"📄 **File:** {story_details.get('file_path', 'N/A')}",
                    "",
                ]

                if story_details.get("statement"):
                    desc_parts.append("📖 **Story Statement:**")
                    desc_parts.append(story_details["statement"])
                    desc_parts.append("")

                desc_parts.append("✅ **Acceptance Criteria:** See checklist below")
                desc_parts.append("")
                desc_parts.append("📖 See story file for full details (implementation guidance, dev notes, testing requirements)")

                desc = "\n".join(desc_parts)
            else:
                # Fallback if no story file found
                card_name = key
                desc = f"Story\nStatus: {status}\n\nNo detailed story file found. Create it with /bmad-create-story"

        try:
            if card_exists:
                # Update existing card
                card = existing_card
                api.update_card(card["id"], name=card_name, desc=desc, idList=list_obj["id"])
                print(f"🔄 Updated card: {card_name} → {list_name}")
                cards_updated += 1
            else:
                # Create new card
                card = api.create_card(list_obj["id"], card_name, desc=desc)
                print(f"✅ Created card: {card_name} → {list_name}")
                cards_created += 1

            # Store card references for linking later
            if key.startswith("epic-"):
                # Track newly created epic cards
                epic_cards[key] = card
            elif "retrospective" not in key:
                # Track story cards
                story_cards[key] = card

            # Add/update priority label if available
            if story_details and story_details.get("priority"):
                try:
                    priority = story_details["priority"]
                    # Determine color based on priority
                    color_map = {
                        "critical": "red",
                        "high": "orange",
                        "medium": "yellow",
                        "low": "green",
                    }
                    priority_lower = priority.lower().split()[0]  # Get first word
                    color = color_map.get(priority_lower, "blue")

                    label_id = api.get_or_create_label(board_id, f"Priority: {priority_lower.capitalize()}", color)
                    api.add_label_to_card(card["id"], label_id)
                    if card_exists:
                        print(f"   ✓ Label: Priority: {priority_lower.capitalize()}")
                    else:
                        print(f"   ✓ Added label: Priority: {priority_lower.capitalize()}")
                except Exception as e:
                    print(f"   ⚠️  Failed to add label: {e}")

            # Add acceptance criteria as checklist items (only on create, not update)
            if not card_exists and story_details and story_details.get("acceptance_criteria"):
                try:
                    checklist = api.create_checklist(card["id"], "Acceptance Criteria")
                    for criteria in story_details["acceptance_criteria"]:
                        api.add_checklist_item(checklist["id"], criteria)
                    print(f"   ✓ Added {len(story_details['acceptance_criteria'])} acceptance criteria")
                except Exception as e:
                    print(f"   ⚠️  Failed to add checklist: {e}")

        except Exception as e:
            print(f"❌ Failed to create/update card {key}: {e}")

    # Update epic card descriptions with titles and link stories as attachments (bidirectional)
    if epic_titles:
        print("\n🔄 Updating epic descriptions with titles...")
        for status, list_obj in lists_by_status.items():
            for card in api.get_list_cards(list_obj["id"]):
                if card["name"].startswith("[EPIC]"):
                    # Extract epic key from card name (e.g., [EPIC] EPIC-0 → epic-0)
                    epic_num = card["name"].replace("[EPIC] EPIC-", "").lower()
                    epic_key = f"epic-{epic_num}"

                    if epic_key in epic_titles:
                        epic_title = epic_titles[epic_key]
                        new_desc = f"**Epic Title:** {epic_title}\n\nStatus: {status}\n\nSee related stories for implementation details."
                        try:
                            api.update_card(card["id"], desc=new_desc)
                            print(f"   ✅ Updated {card['name']}: {epic_title}")
                        except Exception as e:
                            print(f"   ⚠️  Failed to update {card['name']}: {e}")

                    # Attach related stories to epic card (epic → stories)
                    if epic_key in story_to_epic.values():
                        print(f"   📎 Linking stories to {card['name']}...")
                        for story_key, assigned_epic in story_to_epic.items():
                            if assigned_epic == epic_key and story_key in story_cards:
                                try:
                                    story_card = story_cards[story_key]
                                    # Create attachment link to story card - use full URL format
                                    # URL format: https://trello.com/c/{cardId}/{cardNumber}-{cardSlug}
                                    story_url = story_card.get('url')
                                    if not story_url:
                                        # Construct URL from card ID and name
                                        card_slug = story_card['name'].lower().replace(' ', '-').replace(':', '').replace('/', '-')[:50]
                                        story_url = f"https://trello.com/c/{story_card['id']}/1-{card_slug}"
                                    api.create_attachment(
                                        card["id"],
                                        story_url,
                                        f"Story: {story_key}"
                                    )
                                except Exception as e:
                                    # Silently continue if attachment fails (might already exist)
                                    pass

        # Add reverse links: attach epic cards to story cards (stories → epics)
        print("\n🔄 Adding reverse epic links to story cards...")
        for story_key, epic_key in story_to_epic.items():
            if story_key in story_cards and epic_key in epic_cards:
                try:
                    story_card = story_cards[story_key]
                    epic_card = epic_cards[epic_key]
                    # Create attachment link from story card back to epic using card URL
                    epic_url = epic_card.get('url') or f"https://trello.com/c/{epic_card['id']}"
                    api.create_attachment(
                        story_card["id"],
                        epic_url,
                        f"Epic: {epic_key}"
                    )
                    print(f"   ✓ Linked {story_key} → {epic_key}")
                except Exception as e:
                    # Silently continue if attachment fails (might already exist)
                    pass

    print(f"\n✅ Sync complete!")
    print(f"   📝 Created: {cards_created} cards")
    print(f"   🔄 Updated: {cards_updated} cards")
    print(f"   📊 Total stories: {len(dev_status)}")


# ============================================================================
# SYNC FROM TRELLO
# ============================================================================

def sync_from_trello(api: TrelloAPI):
    """Pull status changes from Trello back to sprint-status.yaml."""
    print("🔄 Syncing Trello → sprint-status.yaml...")

    # Load current sprint status
    sprint_status = load_sprint_status()
    dev_status = sprint_status.get("development_status", {})

    # Get board
    board = api.get_board_by_name(TRELLO_BOARD_NAME)
    if not board:
        print(f"❌ Board not found: {TRELLO_BOARD_NAME}")
        return

    board_id = board["id"]

    # Map list names to statuses
    lists_by_name = {}
    for list_obj in api.get_board_lists(board_id):
        lists_by_name[list_obj["name"]] = list_obj

    # Check each card and update status
    updates = 0
    for list_name, list_obj in lists_by_name.items():
        if list_name not in LIST_TO_STATUS:
            print(f"⏭️  Unknown list (skipping): {list_name}")
            continue

        new_status = LIST_TO_STATUS[list_name]

        for card in api.get_list_cards(list_obj["id"]):
            card_name = card["name"]

            # Extract story key from card name
            if card_name.startswith("[EPIC]"):
                story_key = card_name.replace("[EPIC] ", "").lower()
            elif card_name.startswith("[RETRO]"):
                story_key = card_name.replace("[RETRO] ", "").lower()
            else:
                story_key = card_name

            # Update if status changed
            if story_key in dev_status:
                old_status = dev_status[story_key]
                if old_status != new_status:
                    dev_status[story_key] = new_status
                    print(f"✅ Updated {story_key}: {old_status} → {new_status}")
                    updates += 1

    # Save updated sprint status
    if updates > 0:
        save_sprint_status(sprint_status)
        print(f"\n✅ Sync complete! Updated {updates} statuses")
    else:
        print("\n✅ Sync complete! No changes detected")


# ============================================================================
# BIDIRECTIONAL SYNC
# ============================================================================

def sync_both(api: TrelloAPI):
    """Run both syncs: to-trello first, then from-trello."""
    sync_to_trello(api)
    print("\n" + "="*60 + "\n")
    sync_from_trello(api)


# ============================================================================
# MAIN
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Sync sprint-status.yaml with Trello board"
    )
    parser.add_argument(
        "--sync-to-trello",
        action="store_true",
        help="Populate Trello from sprint-status.yaml",
    )
    parser.add_argument(
        "--sync-from-trello",
        action="store_true",
        help="Update sprint-status.yaml from Trello",
    )
    parser.add_argument(
        "--sync",
        action="store_true",
        help="Run both syncs (default)",
    )

    args = parser.parse_args()

    # Default to --sync if no args
    if not (args.sync_to_trello or args.sync_from_trello or args.sync):
        args.sync = True

    # Initialize Trello API
    try:
        api = TrelloAPI(TRELLO_API_KEY, TRELLO_API_TOKEN)
    except ValueError as e:
        print(f"❌ {e}")
        sys.exit(1)

    # Run requested syncs
    try:
        if args.sync_to_trello:
            sync_to_trello(api)
        elif args.sync_from_trello:
            sync_from_trello(api)
        elif args.sync:
            sync_both(api)
    except requests.exceptions.RequestException as e:
        print(f"❌ Trello API error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
