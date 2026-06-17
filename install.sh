#!/usr/bin/env bash
# no-botshit — installer
#
# One-line install:
#   curl -fsSL https://raw.githubusercontent.com/boutsioukisbrothers/no-botshit/main/install.sh | bash

set -euo pipefail

REPO="boutsioukisbrothers/no-botshit"
SKILL_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/no-botshit"
SKILL_URL="https://raw.githubusercontent.com/$REPO/main/skills/no-botshit/SKILL.md"

echo "no-botshit: installing..."

# Check for curl or wget
if command -v curl >/dev/null 2>&1; then
  FETCH="curl -fsSL"
elif command -v wget >/dev/null 2>&1; then
  FETCH="wget -qO-"
else
  echo "no-botshit: need curl or wget." >&2
  exit 1
fi

# Create skill directory
mkdir -p "$SKILL_DIR"

# Download SKILL.md
$FETCH "$SKILL_URL" > "$SKILL_DIR/SKILL.md"

echo "no-botshit: installed at $SKILL_DIR"
echo "no-botshit: restart Claude Code — skill loads automatically."
