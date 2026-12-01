#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

LANG_CODE="en"
TARGET="antigravity"
MODE=""
WORKSPACE_PATH=""

usage() {
  echo "Usage:"
  echo "  $0 [--lang en|vi] [--target antigravity|claude|cursor|copilot|codex|windsurf|all] --global"
  echo "  $0 [--lang en|vi] [--target antigravity|claude|cursor|copilot|codex|windsurf|all] --workspace /path/to/project"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --lang)
      [[ $# -ge 2 ]] || usage
      LANG_CODE="$2"
      shift 2
      ;;
    --target)
      [[ $# -ge 2 ]] || usage
      TARGET="$2"
      shift 2
      ;;
    --global)
      MODE="global"
      shift
      ;;
    --workspace)
      [[ $# -ge 2 ]] || usage
      MODE="workspace"
      WORKSPACE_PATH="$2"
      shift 2
      ;;
    *)
      usage
      ;;
  esac
done

if [[ "$LANG_CODE" != "en" && "$LANG_CODE" != "vi" ]]; then
  echo "Error: --lang must be 'en' or 'vi'."
  exit 1
fi

if [[ -z "$MODE" ]]; then
  usage
fi

resolve_dest() {
  local t="$1"
  if [[ "$MODE" == "global" ]]; then
    case "$t" in
      antigravity) echo "$HOME/.gemini/config/skills" ;;
      claude)      echo "$HOME/.claude/skills" ;;
      cursor)      echo "$HOME/.cursor/skills" ;;
      copilot)     echo "$HOME/.copilot/skills" ;;
      codex)       echo "$HOME/.codex/skills" ;;
      windsurf)    echo "$HOME/.codeium/windsurf/skills" ;;
      *) echo "Error: unknown target '$t'" >&2; exit 1 ;;
    esac
  else
    case "$t" in
      antigravity) echo "$WORKSPACE_PATH/.agents/skills" ;;
      claude)      echo "$WORKSPACE_PATH/.claude/skills" ;;
      cursor)      echo "$WORKSPACE_PATH/.cursor/skills" ;;
      copilot)     echo "$WORKSPACE_PATH/.github/skills" ;;
      codex)       echo "$WORKSPACE_PATH/.codex/skills" ;;
      windsurf)    echo "$WORKSPACE_PATH/.windsurf/skills" ;;
      *) echo "Error: unknown target '$t'" >&2; exit 1 ;;
    esac
  fi
}

TARGETS=()
if [[ "$TARGET" == "all" ]]; then
  TARGETS=(antigravity claude cursor copilot codex windsurf)
else
  TARGETS=("$TARGET")
fi

SRC_SKILLS="$REPO_ROOT/skills/$LANG_CODE"

for t in "${TARGETS[@]}"; do
  DEST="$(resolve_dest "$t")"
  mkdir -p "$DEST"
  count=0
  for skill_path in "$SRC_SKILLS"/*; do
    if [[ -d "$skill_path" && -f "$skill_path/SKILL.md" ]]; then
      skill_name="$(basename "$skill_path")"
      rm -rf "$DEST/$skill_name"
      cp -r "$skill_path" "$DEST/$skill_name"
      count=$((count + 1))
    fi
  done
  echo "Installed [$LANG_CODE -> $t]: $count skills -> $DEST"
done
