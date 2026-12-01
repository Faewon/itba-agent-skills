#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

LANG_CODE="en"
MODE=""
WORKSPACE_PATH=""

usage() {
  echo "Usage:"
  echo "  $0 [--lang en|vi] --global"
  echo "  $0 [--lang en|vi] --workspace /path/to/project"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --lang)
      [[ $# -ge 2 ]] || usage
      LANG_CODE="$2"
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

if [[ "$MODE" == "global" ]]; then
  DEST="$HOME/.gemini/config/skills"
elif [[ "$MODE" == "workspace" ]]; then
  DEST="$WORKSPACE_PATH/.agents/skills"
else
  usage
fi

SRC_SKILLS="$REPO_ROOT/skills/$LANG_CODE"
mkdir -p "$DEST"

count=0
for skill_path in "$SRC_SKILLS"/*; do
  if [[ -d "$skill_path" && -f "$skill_path/SKILL.md" ]]; then
    skill_name="$(basename "$skill_path")"
    rm -rf "$DEST/$skill_name"
    cp -r "$skill_path" "$DEST/$skill_name"
    echo "Installed [$LANG_CODE]: $skill_name -> $DEST/$skill_name"
    count=$((count + 1))
  fi
done

echo "Done! Installed $count ITBA Agent Skills ($LANG_CODE) into $DEST"
