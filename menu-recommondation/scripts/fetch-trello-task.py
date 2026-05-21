#!/usr/bin/env python3
import os
import sys
import requests
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

TRELLO_KEY = os.getenv("TRELLO_API_KEY")
TRELLO_TOKEN = os.getenv("TRELLO_TOKEN")
BOARD_ID = os.getenv("TRELLO_BOARD_ID")

BASE_URL = "https://api.trello.com/1"

def ensure_credentials():
    """Check that all credentials are set"""
    if not all([TRELLO_KEY, TRELLO_TOKEN, BOARD_ID]):
        print("❌ Missing credentials. Set these environment variables:")
        print("   export TRELLO_API_KEY=your_key")
        print("   export TRELLO_TOKEN=your_token")
        print("   export TRELLO_BOARD_ID=your_board_id")
        sys.exit(1)

def get_current_user():
    """Get current user's ID and name"""
    url = f"{BASE_URL}/members/me"
    params = {"key": TRELLO_KEY, "token": TRELLO_TOKEN}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_board_lists():
    """Fetch all lists from board"""
    url = f"{BASE_URL}/boards/{BOARD_ID}/lists"
    params = {"key": TRELLO_KEY, "token": TRELLO_TOKEN}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_list_cards(list_id):
    """Fetch cards from a specific list"""
    url = f"{BASE_URL}/lists/{list_id}/cards"
    params = {
        "key": TRELLO_KEY,
        "token": TRELLO_TOKEN,
        "members": "true"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_card_checklists(card_id):
    """Fetch checklists for a card"""
    url = f"{BASE_URL}/cards/{card_id}/checklists"
    params = {"key": TRELLO_KEY, "token": TRELLO_TOKEN}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def is_assigned_to_user(card, user_id):
    """Check if card is assigned to the user"""
    members = card.get("idMembers", [])
    return user_id in members

def generate_task_md(card):
    """Convert Trello card to task.md"""
    title = card["name"]
    desc = card.get("desc", "")
    card_id = card["id"]
    card_short_id = card.get("idShort", 0)  # Trello card number (1, 2, 3, etc.)
    url = card.get("url", "")

    # Use Trello card ID for task numbering
    slug = title.lower().replace(" ", "-").replace("/", "").replace(".", "")[:40]

    # Get checklists for acceptance criteria
    checklists = get_card_checklists(card_id)
    criteria = []
    for checklist in checklists:
        for item in checklist.get("checkItems", []):
            status = "x" if item["state"] == "complete" else " "
            criteria.append(f"- [{status}] {item['name']}")

    criteria_text = "\n".join(criteria) if criteria else "- [ ] Add acceptance criteria"

    # Get assigned members
    members = [m["fullName"] for m in card.get("members", [])]
    members_text = ", ".join(members) if members else "Unassigned"

    # Get labels
    labels = [l["name"] for l in card.get("labels", [])]
    labels_text = ", ".join(labels) if labels else "None"

    content = f"""# Task: {title}

**Trello Card:** {url}

## Goal
{desc if desc else "See Trello card for details"}

## Acceptance Criteria
{criteria_text}

## Notes
- Assigned to: {members_text}
- Labels: {labels_text}
- Due date: {card.get('due', 'None')}
"""

    task_file = Path(f"ai/tasks/task_{card_short_id}_{slug}.md")
    task_file.parent.mkdir(parents=True, exist_ok=True)
    task_file.write_text(content)
    print(f"✓ Created {task_file}")

def main():
    ensure_credentials()

    # Get current user
    print("🔍 Fetching your Trello profile...")
    current_user = get_current_user()
    user_id = current_user["id"]
    user_name = current_user["fullName"]
    print(f"✓ Logged in as: {user_name}")

    # Get board lists
    print(f"🔍 Fetching board lists...")
    lists = get_board_lists()

    # Find "To Do" list
    todo_list = next((l for l in lists if l["name"].lower() == "to do"), None)
    if not todo_list:
        print("❌ 'To Do' list not found on board")
        print(f"Available lists: {', '.join([l['name'] for l in lists])}")
        sys.exit(1)

    print(f"✓ Found 'To Do' list")

    # Fetch cards assigned to current user
    print(f"🔍 Fetching cards assigned to you...")
    cards = get_list_cards(todo_list["id"])
    assigned_cards = [c for c in cards if is_assigned_to_user(c, user_id)]

    if not assigned_cards:
        print("ℹ️  No cards assigned to you in 'To Do' list")
        return

    print(f"✓ Found {len(assigned_cards)} card(s) assigned to you\n")

    # Generate task files
    for card in assigned_cards:
        generate_task_md(card)

    print(f"\n✅ Generated {len(assigned_cards)} task file(s) in ai/tasks/")

if __name__ == "__main__":
    main()
