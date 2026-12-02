#!/usr/bin/env bash
set -euo pipefail

# Zero-clone one-line installer for ITBA Agent Skills
# Example:
#   curl -fsSL https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.sh | bash -s -- --lang en --target antigravity --global

REPO_OWNER="${ITBA_REPO_OWNER:-Faewon}"
REPO_NAME="${ITBA_REPO_NAME:-itba-agent-skills}"
REPO_REF="${ITBA_REPO_REF:-main}"

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "ITBA Agent Skills One-Line Bootstrapper"
  echo "Usage:"
  echo "  curl -fsSL https://raw.githubusercontent.com/${REPO_OWNER}/${REPO_NAME}/${REPO_REF}/scripts/bootstrap.sh | bash -s -- [install.sh options]"
  echo ""
  echo "Examples:"
  echo "  ... | bash -s -- --lang en --target claude --global"
  echo "  ... | bash -s -- --lang vi --target antigravity --global"
  echo "  ... | bash -s -- --lang zh --target cursor --skill ba-brd-writer,ba-erd-data-model --workspace /path/to/project"
  exit 0
fi

TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

TARBALL_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}/archive/refs/heads/${REPO_REF}.tar.gz"
SRC_DIR=""

if command -v curl >/dev/null 2>&1 && command -v tar >/dev/null 2>&1; then
  echo "Downloading ${REPO_OWNER}/${REPO_NAME} (${REPO_REF})..."
  curl -fsSL "$TARBALL_URL" | tar -xz -C "$TMP_DIR"
  SRC_DIR="$(find "$TMP_DIR" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
elif command -v git >/dev/null 2>&1; then
  echo "Cloning ${REPO_OWNER}/${REPO_NAME} (${REPO_REF})..."
  git clone --depth 1 --branch "$REPO_REF" "https://github.com/${REPO_OWNER}/${REPO_NAME}.git" "$TMP_DIR/repo"
  SRC_DIR="$TMP_DIR/repo"
else
  echo "Error: requires either (curl + tar) or git." >&2
  exit 1
fi

if [[ -z "$SRC_DIR" || ! -x "$SRC_DIR/scripts/install.sh" ]]; then
  echo "Error: failed to locate scripts/install.sh in downloaded archive." >&2
  exit 1
fi

exec bash "$SRC_DIR/scripts/install.sh" "$@"
