#!/bin/bash
set -e

# JIRA Sync Skill Script
# Syncs sprint stories between sprint-status.yaml and JIRA board

PROJECT_ROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )/../../.." && pwd )"
cd "$PROJECT_ROOT"

# Parse arguments
COMMAND="${1:---sync-to-jira}"

# Color output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# ============================================================================
# SETUP WIZARD
# ============================================================================

setup_wizard() {
  echo -e "${GREEN}🎯 JIRA Sync Setup Wizard${NC}"
  echo ""
  echo "This will help you set up JIRA sync in 4 steps."
  echo ""

  # Step 1: Get JIRA base URL
  echo -e "${YELLOW}Step 1: JIRA Instance URL${NC}"
  echo "Example: https://your-domain.atlassian.net"
  read -p "Enter your JIRA base URL: " BASE_URL

  if [ -z "$BASE_URL" ]; then
    echo -e "${RED}❌ JIRA base URL is required${NC}"
    exit 1
  fi

  # Step 2: Get email
  echo ""
  echo -e "${YELLOW}Step 2: JIRA Email${NC}"
  echo "This is the email associated with your JIRA account"
  read -p "Enter your JIRA email: " EMAIL

  if [ -z "$EMAIL" ]; then
    echo -e "${RED}❌ JIRA email is required${NC}"
    exit 1
  fi

  # Step 3: Get API token
  echo ""
  echo -e "${YELLOW}Step 3: JIRA API Token${NC}"
  echo "Create one at: <JIRA_URL>/secure/ViewProfile.jspa?selectedTab=atlassian_token"
  read -p "Enter your JIRA API token: " API_TOKEN

  if [ -z "$API_TOKEN" ]; then
    echo -e "${RED}❌ JIRA API token is required${NC}"
    exit 1
  fi

  # Step 4: Get project key
  echo ""
  echo -e "${YELLOW}Step 4: JIRA Project Key${NC}"
  echo "Example: PROJ (visible in issue keys like PROJ-123)"
  read -p "Enter your JIRA project key: " PROJECT_KEY

  if [ -z "$PROJECT_KEY" ]; then
    echo -e "${RED}❌ JIRA project key is required${NC}"
    exit 1
  fi

  # Create .env file
  echo ""
  echo -e "${YELLOW}Creating .env file${NC}"
  cat > .env << EOF
export JIRA_BASE_URL="$BASE_URL"
export JIRA_EMAIL="$EMAIL"
export JIRA_API_TOKEN="$API_TOKEN"
export JIRA_PROJECT_KEY="$PROJECT_KEY"
EOF
  echo -e "${GREEN}✅ Created .env file${NC}"

  # Install dependencies
  echo ""
  echo -e "${YELLOW}Installing Python dependencies${NC}"
  if command -v python3 &> /dev/null; then
    python3 -m pip install -r .claude/scripts/requirements-jira.txt -q
    echo -e "${GREEN}✅ Installed dependencies${NC}"
  else
    echo -e "${RED}❌ python3 not found${NC}"
    exit 1
  fi

  echo ""
  echo -e "${GREEN}✅ Setup complete!${NC}"
  echo ""
  echo "Next steps:"
  echo "  1. Run: /jira-sync"
  echo "  2. Check your JIRA project for sprint stories!"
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
    echo "  /jira-sync --setup"
    echo ""
    exit 1
  fi

  # Check Python is installed
  if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ python3 not found${NC}"
    exit 1
  fi

  # Check script exists
  if [ ! -f ".claude/scripts/jira-sync.py" ]; then
    echo -e "${RED}❌ .claude/scripts/jira-sync.py not found${NC}"
    exit 1
  fi
}

# ============================================================================
# HELP
# ============================================================================

show_help() {
  cat << EOF
JIRA Sync Skill - Sync sprint stories to JIRA board

USAGE:
  /jira-sync [OPTION]

OPTIONS:
  --setup                  Interactive setup wizard (one-time)
  --sync-to-jira           Populate JIRA from sprint stories (default)
  --sync-from-jira         Pull changes from JIRA back to YAML
  --sync                   Bidirectional sync (both directions)
  --help, -h              Show this help message

EXAMPLES:
  /jira-sync                    # Push stories to JIRA
  /jira-sync --sync-from-jira   # Pull JIRA changes back to YAML
  /jira-sync --sync             # Bidirectional sync
  /jira-sync --setup            # Interactive setup

DOCS:
  Full documentation: .claude/skills/bmad-jira-sync/SKILL.md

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
  --sync-to-jira|--sync-from-jira|--sync)
    check_prerequisites

    # Load environment
    source .env

    # Check credentials are set
    if [ -z "$JIRA_BASE_URL" ] || [ -z "$JIRA_EMAIL" ] || [ -z "$JIRA_API_TOKEN" ] || [ -z "$JIRA_PROJECT_KEY" ]; then
      echo -e "${RED}❌ JIRA credentials not set in .env${NC}"
      exit 1
    fi

    # Run sync
    echo -e "${GREEN}🔄 Running JIRA sync: $COMMAND${NC}"
    python3 .claude/scripts/jira-sync.py "$COMMAND"
    ;;
  *)
    # Default to --sync-to-jira
    check_prerequisites
    source .env

    if [ -z "$JIRA_BASE_URL" ] || [ -z "$JIRA_EMAIL" ] || [ -z "$JIRA_API_TOKEN" ] || [ -z "$JIRA_PROJECT_KEY" ]; then
      echo -e "${RED}❌ JIRA credentials not set in .env${NC}"
      exit 1
    fi

    echo -e "${GREEN}🔄 Running JIRA sync: --sync-to-jira${NC}"
    python3 .claude/scripts/jira-sync.py --sync-to-jira
    ;;
esac
