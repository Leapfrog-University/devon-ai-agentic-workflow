#!/bin/bash
set -e

# Trello Sync Skill Script
# Syncs sprint stories between sprint-status.yaml and Trello board

PROJECT_ROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )/../../.." && pwd )"
cd "$PROJECT_ROOT"

# Parse arguments
COMMAND="${1:---sync-to-trello}"

# Color output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# ============================================================================
# SETUP WIZARD
# ============================================================================

setup_wizard() {
  echo -e "${GREEN}🎯 Trello Sync Setup Wizard${NC}"
  echo ""
  echo "This will help you set up Trello sync in 3 steps."
  echo ""

  # Step 1: Get credentials
  echo -e "${YELLOW}Step 1: Get Trello Credentials${NC}"
  echo "1. Go to https://trello.com/app-key"
  echo "2. Copy your API Key (32-character string)"
  echo "3. Click 'Tokens' → Create a new token"
  echo "4. Copy your API Token"
  echo ""

  read -p "Enter your Trello API Key: " API_KEY
  read -p "Enter your Trello API Token: " API_TOKEN

  if [ -z "$API_KEY" ] || [ -z "$API_TOKEN" ]; then
    echo -e "${RED}❌ API Key and Token are required${NC}"
    exit 1
  fi

  # Step 2: Create .env file
  echo ""
  echo -e "${YELLOW}Step 2: Create .env file${NC}"
  cat > .env << EOF
export TRELLO_API_KEY="$API_KEY"
export TRELLO_API_TOKEN="$API_TOKEN"
EOF
  echo -e "${GREEN}✅ Created .env file${NC}"

  # Step 3: Install dependencies
  echo ""
  echo -e "${YELLOW}Step 3: Install Python dependencies${NC}"
  if command -v python3 &> /dev/null; then
    python3 -m pip install -r .claude/scripts/requirements-trello.txt -q
    echo -e "${GREEN}✅ Installed dependencies${NC}"
  else
    echo -e "${RED}❌ python3 not found${NC}"
    exit 1
  fi

  echo ""
  echo -e "${GREEN}✅ Setup complete!${NC}"
  echo ""
  echo "Next steps:"
  echo "  1. Run: /trello-sync"
  echo "  2. Open Trello board: field-time-and-attendance"
  echo "  3. See your sprint stories on the board!"
  echo ""
}

# ============================================================================
# CHECK PREREQUISITES
# ============================================================================

check_prerequisites() {
  # Check .env exists
  if [ ! -f ".env" ]; then
    echo -e "${RED}❌ .env file not found${NC}"
    echo ""
    echo "Run setup first:"
    echo "  /trello-sync --setup"
    echo ""
    exit 1
  fi

  # Check Python is installed
  if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ python3 not found${NC}"
    exit 1
  fi

  # Check script exists
  if [ ! -f ".claude/scripts/trello-sync.py" ]; then
    echo -e "${RED}❌ .claude/scripts/trello-sync.py not found${NC}"
    exit 1
  fi
}

# ============================================================================
# HELP
# ============================================================================

show_help() {
  cat << EOF
Trello Sync Skill - Sync sprint stories to Trello board

USAGE:
  /trello-sync [OPTION]

OPTIONS:
  --setup                  Interactive setup wizard (one-time)
  --sync-to-trello         Populate Trello from sprint stories (default)
  --sync-from-trello       Pull changes from Trello back to YAML
  --sync                   Bidirectional sync (both directions)
  --help, -h              Show this help message

EXAMPLES:
  /trello-sync                    # Push stories to Trello
  /trello-sync --sync-from-trello # Pull Trello changes back to YAML
  /trello-sync --sync             # Bidirectional sync
  /trello-sync --setup            # Interactive setup

DOCS:
  Full documentation: .claude/skills/bmad-trello-sync/SKILL.md

EOF
}

# ============================================================================
# MAIN
# ============================================================================

case "$COMMAND" in
  --setup)
    setup_wizard
    ;;
  --help|-h)
    show_help
    ;;
  --sync-to-trello|--sync-from-trello|--sync)
    check_prerequisites

    # Load environment
    source .env

    # Check credentials are set
    if [ -z "$TRELLO_API_KEY" ] || [ -z "$TRELLO_API_TOKEN" ]; then
      echo -e "${RED}❌ Trello credentials not set in .env${NC}"
      exit 1
    fi

    # Run sync
    echo -e "${GREEN}🔄 Running Trello sync: $COMMAND${NC}"
    python3 .claude/scripts/trello-sync.py "$COMMAND"
    ;;
  *)
    # Default to --sync-to-trello
    check_prerequisites
    source .env

    if [ -z "$TRELLO_API_KEY" ] || [ -z "$TRELLO_API_TOKEN" ]; then
      echo -e "${RED}❌ Trello credentials not set in .env${NC}"
      exit 1
    fi

    echo -e "${GREEN}🔄 Running Trello sync: --sync-to-trello${NC}"
    python3 .claude/scripts/trello-sync.py --sync-to-trello
    ;;
esac
