#!/usr/bin/env bash
# Runs once when the codespace / dev container is created.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
CODEX_VERSION="0.169.0"   # pinned: bump only after a dry run (see facilitator/session-notes.md)

echo "==> System tools (ripgrep, jq, bubblewrap)"
# The python base image ships a Yarn apt source with an expired signing key, which makes
# `apt-get update` fail. We don't need Yarn, so drop that source.
sudo rm -f /etc/apt/sources.list.d/yarn.list
sudo apt-get update -qq
sudo apt-get install -y -qq ripgrep jq bubblewrap >/dev/null

echo "==> Python packages"
pip install --quiet --disable-pip-version-check -r "$REPO_DIR/requirements.txt"

echo "==> Codex CLI $CODEX_VERSION"
npm install -g --silent "@openai/codex@$CODEX_VERSION"

echo "==> Load .env into every new terminal"
LINE="set -a; [ -f \"$REPO_DIR/.env\" ] && . \"$REPO_DIR/.env\"; set +a"
grep -qxF "$LINE" ~/.bashrc || echo "$LINE" >> ~/.bashrc

echo "==> .env"
[ -f "$REPO_DIR/.env" ] || cp "$REPO_DIR/.env.example" "$REPO_DIR/.env"

echo "==> Codex config"
bash "$REPO_DIR/scripts/configure-codex.sh"

echo "==> Break-it material"
python3 "$REPO_DIR/break-it/make_big_log.py"

echo
echo "Done. Open a NEW terminal and run ./check.sh"
