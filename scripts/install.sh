#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

LANG_CODE="en"
TARGET="antigravity"
MODE=""
WORKSPACE_PATH=""
SKILLS_FILTER=""
LIST_ONLY="false"

usage() {
  echo "Usage:"
  echo "  $0 [--lang en|vi|zh|ja] --list"
  echo "  $0 [--lang en|vi|zh|ja] [--target antigravity|claude|cursor|copilot|codex|windsurf|all] [--skill name1,name2] --global"
  echo "  $0 [--lang en|vi|zh|ja] [--target antigravity|claude|cursor|copilot|codex|windsurf|all] [--skill name1,name2] --workspace /path/to/project"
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
    --skill|--skills)
      [[ $# -ge 2 ]] || usage
      SKILLS_FILTER="$2"
      shift 2
      ;;
    --list)
      LIST_ONLY="true"
      shift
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
    -h|--help)
      usage
      ;;
    *)
      usage
      ;;
  esac
done

if [[ "$LANG_CODE" != "en" && "$LANG_CODE" != "vi" && "$LANG_CODE" != "zh" && "$LANG_CODE" != "ja" ]]; then
  echo "Error: --lang must be 'en', 'vi', 'zh', or 'ja'." >&2
  exit 1
fi

SRC_SKILLS="$REPO_ROOT/skills/$LANG_CODE"

if [[ "$LIST_ONLY" == "true" ]]; then
  echo "Available ITBA Agent Skills ($LANG_CODE):"
  for skill_path in "$SRC_SKILLS"/*; do
    if [[ -d "$skill_path" && -f "$skill_path/SKILL.md" ]]; then
      echo "  - $(basename "$skill_path")"
    fi
  done
  exit 0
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

SELECTED_PATHS=()
if [[ -n "$SKILLS_FILTER" ]]; then
  IFS=',' read -r -a REQUESTED <<< "$SKILLS_FILTER"
  for req in "${REQUESTED[@]}"; do
    trimmed="${req// /}"
    [[ -n "$trimmed" ]] || continue
    cand="$SRC_SKILLS/$trimmed"
    if [[ ! -d "$cand" || ! -f "$cand/SKILL.md" ]]; then
      echo "Error: skill '$trimmed' not found in $SRC_SKILLS (use --list to view available skills)." >&2
      exit 1
    fi
    SELECTED_PATHS+=("$cand")
  done
else
  for skill_path in "$SRC_SKILLS"/*; do
    if [[ -d "$skill_path" && -f "$skill_path/SKILL.md" ]]; then
      SELECTED_PATHS+=("$skill_path")
    fi
  done
fi

TARGETS=()
if [[ "$TARGET" == "all" ]]; then
  TARGETS=(antigravity claude cursor copilot codex windsurf)
else
  TARGETS=("$TARGET")
fi

for t in "${TARGETS[@]}"; do
  DEST="$(resolve_dest "$t")"
  mkdir -p "$DEST"
  count=0
  for skill_path in "${SELECTED_PATHS[@]}"; do
    skill_name="$(basename "$skill_path")"
    rm -rf "$DEST/$skill_name"
    cp -r "$skill_path" "$DEST/$skill_name"
    count=$((count + 1))
  done
  echo "Installed [$LANG_CODE -> $t]: $count skill(s) -> $DEST"
done
