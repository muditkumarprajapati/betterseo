#!/usr/bin/env bash
set -euo pipefail

PROJECT_INSTALL=false
TARGET_DIR="$(pwd)"
AGENT_FILTER="auto"
DRY_RUN=false
REPO_URL="${BETTERSEO_REPO:-https://github.com/muditkumarprajapati/betterseo.git}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    -p|--project) PROJECT_INSTALL=true; shift ;;
    -d|--dir) TARGET_DIR="$2"; shift 2 ;;
    -a|--agent) AGENT_FILTER="$2"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help)
      echo "Usage: install.sh [--project] [--dir <path>] [--agent auto|claude|codex|antigravity|all] [--dry-run]"
      exit 0
      ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP_CLONE=""
cleanup() { [[ -n "$TMP_CLONE" && -d "$TMP_CLONE" ]] && rm -rf "$TMP_CLONE"; }
trap cleanup EXIT

if [[ -d "$SCRIPT_DIR/skills/betterseo" ]]; then
  SRC_ROOT="$SCRIPT_DIR"
else
  TMP_CLONE="$(mktemp -d)"
  echo "Downloading betterseo from $REPO_URL..."
  git clone --depth 1 "$REPO_URL" "$TMP_CLONE" >/dev/null
  SRC_ROOT="$TMP_CLONE"
fi

SKILL_SRC="$SRC_ROOT/skills/betterseo"
CLAUDE_CMD_SRC="$SRC_ROOT/adapters/claude/commands/betterseo.md"

install_skill() {
  local dest="$1"
  local label="$2"
  if $DRY_RUN; then
    echo "[dry-run] Would install $label -> $dest"
    return
  fi
  mkdir -p "$dest"
  cp -R "$SKILL_SRC/"* "$dest/"
  echo "Installed $label -> $dest"
}

install_claude_cmd() {
  local dest="$1"
  if [[ -f "$CLAUDE_CMD_SRC" ]]; then
    if $DRY_RUN; then
      echo "[dry-run] Would install Claude command -> $dest/betterseo.md"
      return
    fi
    mkdir -p "$dest"
    cp "$CLAUDE_CMD_SRC" "$dest/betterseo.md"
  fi
}

has_claude=false; has_codex=false; has_agy=false
if [[ "$AGENT_FILTER" == "all" ]]; then
  has_claude=true; has_codex=true; has_agy=true
elif [[ "$AGENT_FILTER" != "auto" ]]; then
  case "$AGENT_FILTER" in
    claude) has_claude=true ;;
    codex) has_codex=true ;;
    antigravity) has_agy=true ;;
    *) echo "Unknown agent: $AGENT_FILTER"; exit 1 ;;
  esac
else
  { command -v claude >/dev/null 2>&1 || [[ -d "$HOME/.claude" ]]; } && has_claude=true
  { command -v codex >/dev/null 2>&1 || [[ -d "$HOME/.codex" ]]; } && has_codex=true
  { command -v agy >/dev/null 2>&1 || [[ -d "$HOME/.gemini" ]]; } && has_agy=true
fi

if ! $has_claude && ! $has_codex && ! $has_agy; then
  echo "No specific agent CLI/config detected; installing to cross-agent ~/.agents/skills/betterseo"
  if $PROJECT_INSTALL; then
    install_skill "$TARGET_DIR/.agents/skills/betterseo" "Cross-Agent (project)"
  else
    install_skill "$HOME/.agents/skills/betterseo" "Cross-Agent (global)"
  fi
  exit 0
fi

if $PROJECT_INSTALL; then
  $has_claude && install_skill "$TARGET_DIR/.claude/skills/betterseo" "Claude Code (project)" && install_claude_cmd "$TARGET_DIR/.claude/commands"
  $has_codex && install_skill "$TARGET_DIR/.codex/skills/betterseo" "Codex CLI (project)"
  $has_agy && install_skill "$TARGET_DIR/.agents/skills/betterseo" "Antigravity / Cross-Agent (project)"
else
  $has_claude && install_skill "$HOME/.claude/skills/betterseo" "Claude Code (global)" && install_claude_cmd "$HOME/.claude/commands"
  $has_codex && install_skill "$HOME/.codex/skills/betterseo" "Codex CLI (global)"
  $has_agy && install_skill "$HOME/.gemini/config/skills/betterseo" "Google Antigravity (global)"
  $has_agy && install_skill "$HOME/.agents/skills/betterseo" "Cross-Agent (global)"
fi

echo "Done! Trigger the skill in your agent with: /betterseo setup"
