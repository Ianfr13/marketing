#!/usr/bin/env bash

# GTM Helper Script
# Simplifies calling GTM MCP tools via mcp-router
#
# Usage:
#   ./gtm_call.sh list_accounts
#   ./gtm_call.sh create_container --account 123456 --name "example.com - Web" --type web
#   ./gtm_call.sh list_tags --workspace 789
#   ./gtm_call.sh publish_version --workspace 789 --name "Add GA4" --description "Initial GA4 setup"

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Default values
MCP_ROUTER_CMD="mcp-router call_tool"
SERVER="gtm"
VERBOSE=0

# Help text
show_help() {
  cat <<EOF
GTM Helper Script - Simplifies GTM MCP tool calls via mcp-router

USAGE:
  $0 <command> [options]

COMMON COMMANDS:

  Account & Container:
    list_accounts                       List all GTM accounts
    get_account --account ID            Get account details
    create_account --name "Company"     Create new account

    list_containers --account ID        List containers in account
    create_container --account ID --name "site.com - Web" --type web

  Workspace & Version:
    list_workspaces --container GTM-XXX List workspaces
    create_workspace --container GTM-XXX --name "Feature" --desc "Description"

    list_versions --container GTM-XXX   List published versions
    publish_version --workspace ID --name "Version name" --desc "Description"
    restore_version --version ID        Rollback to version

  Tags, Triggers, Variables:
    list_tags --workspace ID            List all tags
    list_triggers --workspace ID        List all triggers
    list_variables --workspace ID       List all variables

    enable_builtin_vars --container GTM-XXX --vars "pageUrl,clickUrl,clickText"

  Folders:
    list_folders --workspace ID         List folders
    create_folder --workspace ID --name "Analytics"

OPTIONS:
  --account ID        Account ID
  --container ID      Container ID (GTM-XXXXXX)
  --workspace ID      Workspace ID
  --version ID        Version ID
  --name TEXT         Name
  --desc TEXT         Description
  --type TYPE         Container type (web, ios, android, server)
  --vars VARS         Comma-separated variable list
  -v, --verbose       Show full JSON request/response
  -h, --help          Show this help

EXAMPLES:

  # List accounts
  $0 list_accounts

  # Create web container
  $0 create_container --account 123456 --name "example.com - Web" --type web

  # Create workspace
  $0 create_workspace --container GTM-XXXXXX --name "Add GA4" --desc "Initial GA4 tracking setup"

  # Enable built-in variables
  $0 enable_builtin_vars --container GTM-XXXXXX --vars "pageUrl,clickUrl,clickText,formId"

  # Publish workspace
  $0 publish_version --workspace 789 --name "Add GA4 tracking" --desc "Configured GA4 tag with All Pages trigger"

NOTES:
  - Requires mcp-router to be running and configured
  - GTM server must be authenticated (OAuth tokens in ~/.mcp-auth/)
  - See REFERENCE.md for detailed tool documentation

EOF
}

# Parse arguments
COMMAND=""
ARGS=()

while [[ $# -gt 0 ]]; do
  case $1 in
    -h|--help)
      show_help
      exit 0
      ;;
    -v|--verbose)
      VERBOSE=1
      shift
      ;;
    --account|--container|--workspace|--version|--name|--desc|--type|--vars)
      ARGS+=("$1" "$2")
      shift 2
      ;;
    *)
      if [[ -z "$COMMAND" ]]; then
        COMMAND="$1"
      else
        ARGS+=("$1")
      fi
      shift
      ;;
  esac
done

# Check command
if [[ -z "$COMMAND" ]]; then
  echo -e "${RED}Error: No command specified${NC}"
  echo "Run '$0 --help' for usage"
  exit 1
fi

# Build arguments JSON based on command
build_arguments() {
  local cmd="$1"
  shift
  local json="{}"

  # Parse key-value pairs
  local account="" container="" workspace="" version="" name="" desc="" type="" vars=""

  while [[ $# -gt 0 ]]; do
    case $1 in
      --account) account="$2"; shift 2 ;;
      --container) container="$2"; shift 2 ;;
      --workspace) workspace="$2"; shift 2 ;;
      --version) version="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --desc) desc="$2"; shift 2 ;;
      --type) type="$2"; shift 2 ;;
      --vars) vars="$2"; shift 2 ;;
      *) shift ;;
    esac
  done

  # Build JSON based on command
  case "$cmd" in
    # Account commands
    list_accounts)
      json='{"action": "list"}'
      ;;
    get_account)
      [[ -z "$account" ]] && { echo -e "${RED}Error: --account required${NC}"; exit 1; }
      json="{\"action\": \"get\", \"accountId\": \"$account\"}"
      ;;
    create_account)
      [[ -z "$name" ]] && { echo -e "${RED}Error: --name required${NC}"; exit 1; }
      json="{\"action\": \"create\", \"name\": \"$name\"}"
      ;;

    # Container commands
    list_containers)
      [[ -z "$account" ]] && { echo -e "${RED}Error: --account required${NC}"; exit 1; }
      json="{\"action\": \"list\", \"accountId\": \"$account\"}"
      ;;
    create_container)
      [[ -z "$account" || -z "$name" || -z "$type" ]] && {
        echo -e "${RED}Error: --account, --name, --type required${NC}"; exit 1;
      }
      json="{\"action\": \"create\", \"accountId\": \"$account\", \"name\": \"$name\", \"type\": \"$type\"}"
      ;;

    # Workspace commands
    list_workspaces)
      [[ -z "$container" ]] && { echo -e "${RED}Error: --container required${NC}"; exit 1; }
      json="{\"action\": \"list\", \"containerId\": \"$container\"}"
      ;;
    create_workspace)
      [[ -z "$container" || -z "$name" ]] && {
        echo -e "${RED}Error: --container, --name required${NC}"; exit 1;
      }
      desc="${desc:-}"
      json="{\"action\": \"create\", \"containerId\": \"$container\", \"name\": \"$name\", \"description\": \"$desc\"}"
      ;;

    # Version commands
    list_versions)
      [[ -z "$container" ]] && { echo -e "${RED}Error: --container required${NC}"; exit 1; }
      json="{\"action\": \"list\", \"containerId\": \"$container\"}"
      ;;
    publish_version)
      [[ -z "$workspace" || -z "$name" ]] && {
        echo -e "${RED}Error: --workspace, --name required${NC}"; exit 1;
      }
      desc="${desc:-}"
      json="{\"action\": \"publish\", \"workspaceId\": \"$workspace\", \"name\": \"$name\", \"description\": \"$desc\"}"
      ;;
    restore_version)
      [[ -z "$version" ]] && { echo -e "${RED}Error: --version required${NC}"; exit 1; }
      json="{\"action\": \"restore\", \"versionId\": \"$version\"}"
      ;;

    # Tag, Trigger, Variable commands
    list_tags|list_triggers|list_variables|list_folders)
      [[ -z "$workspace" ]] && { echo -e "${RED}Error: --workspace required${NC}"; exit 1; }
      json="{\"action\": \"list\", \"workspaceId\": \"$workspace\"}"
      ;;

    # Built-in variables
    enable_builtin_vars)
      [[ -z "$container" || -z "$vars" ]] && {
        echo -e "${RED}Error: --container, --vars required${NC}"; exit 1;
      }
      # Convert comma-separated list to JSON array
      vars_json=$(echo "$vars" | jq -R 'split(",") | map(gsub("^\\s+|\\s+$"; ""))')
      json="{\"action\": \"enable\", \"containerId\": \"$container\", \"variableTypes\": $vars_json}"
      ;;

    # Folder
    create_folder)
      [[ -z "$workspace" || -z "$name" ]] && {
        echo -e "${RED}Error: --workspace, --name required${NC}"; exit 1;
      }
      json="{\"action\": \"create\", \"workspaceId\": \"$workspace\", \"name\": \"$name\"}"
      ;;

    *)
      echo -e "${RED}Error: Unknown command '$cmd'${NC}"
      echo "Run '$0 --help' for available commands"
      exit 1
      ;;
  esac

  echo "$json"
}

# Map command to GTM tool
map_tool() {
  case "$1" in
    list_accounts|get_account|create_account) echo "gtm_account" ;;
    list_containers|create_container) echo "gtm_container" ;;
    list_workspaces|create_workspace) echo "gtm_workspace" ;;
    list_versions|publish_version|restore_version) echo "gtm_version" ;;
    list_tags) echo "gtm_tag" ;;
    list_triggers) echo "gtm_trigger" ;;
    list_variables) echo "gtm_variable" ;;
    enable_builtin_vars) echo "gtm_built_in_variable" ;;
    list_folders|create_folder) echo "gtm_folder" ;;
    *)
      echo -e "${RED}Error: Cannot map command '$1' to GTM tool${NC}" >&2
      exit 1
      ;;
  esac
}

# Main execution
main() {
  local tool
  tool=$(map_tool "$COMMAND")

  local arguments
  arguments=$(build_arguments "$COMMAND" "${ARGS[@]}")

  if [[ $VERBOSE -eq 1 ]]; then
    echo -e "${YELLOW}[DEBUG] Tool: $tool${NC}"
    echo -e "${YELLOW}[DEBUG] Arguments: $arguments${NC}"
    echo -e "${YELLOW}[DEBUG] Calling mcp-router...${NC}"
    echo ""
  fi

  # Execute mcp-router call
  local result
  if result=$(mcp-router call_tool --server "$SERVER" --tool "$tool" --arguments "$arguments" 2>&1); then
    # Pretty print JSON if jq is available
    if command -v jq &> /dev/null; then
      echo "$result" | jq '.'
    else
      echo "$result"
    fi
    echo -e "${GREEN}✓ Success${NC}"
  else
    echo -e "${RED}✗ Error calling GTM tool${NC}"
    echo "$result"
    exit 1
  fi
}

# Check if jq is available (warn if not)
if ! command -v jq &> /dev/null; then
  echo -e "${YELLOW}Warning: jq not installed. Install with: apt install jq${NC}" >&2
fi

# Check if mcp-router is available
if ! command -v mcp-router &> /dev/null; then
  echo -e "${RED}Error: mcp-router not found in PATH${NC}" >&2
  echo "Ensure mcp-router is installed and running" >&2
  exit 1
fi

# Run
main
