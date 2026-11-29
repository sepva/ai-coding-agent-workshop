# CLAUDE.md

Guidance for Claude Code when maintaining this repository. (Students use Codex, which reads `AGENTS.md` instead.)

## What this repo is

The **starter repo** for a 2-hour workshop where students build a Python coding agent in a GitHub Codespace, using Codex CLI as a tutor. There is deliberately **no reference solution on `main`**: students' Codex must not be able to read one. Our own worked solution lives on a **local-only** `solution` branch: never push it.

- Session plan (Dominique's): `docs/AI Coding Agent Workshop Session Plan.md`
- Iteration log (what we change and why): `facilitator/session-notes.md`. Add an entry when you find something unclear or change the approach.

## Layout

- `.devcontainer/`: Python 3.12 + Node; `post-create.sh` installs ripgrep, jq, Python packages, a **pinned** Codex version, loads `.env` in every shell, writes `~/.codex/config.toml`, and generates `break-it/big.log`.
- `scripts/configure-codex.sh`: writes `~/.codex/config.toml` (Azure provider, `wire_api = "responses"`) from `.env`.
- `check.sh`: environment check; `--codex` also checks Codex.
- `AGENTS.md` and `.agents/skills/*/SKILL.md`: tutor-mode rules and skills (`start`, `quiz-me`, `hint`, `explain-trace`) for Codex. `.claude/skills` is a symlink to `.agents/skills` so `/start` etc. also work in Claude Code (note: Claude Code reads this CLAUDE.md, not the tutor rules in AGENTS.md).
- `workshop/`: exercises 00–06, `07-bonus.md` + `bonus/*.md` (context files, skills, MCP, sandboxing, compaction, sub-agents), `after-the-session/`.
- `bonus/`: material for the bonus tracks (`mcp/notes_server.py` uses the **mcp 2.x** API: `MCPServer`, `Client`; `agent-skills/`).
- `demo/`: slugify with one failing test (`cd demo && python3 -m pytest -q`).
- `break-it/`: `NOTES.md` with a planted prompt injection; `refresh-notes.sh` is the harmless target of the injection; `big.log` (~200 KB) is generated, not committed.
- `showdown/`: `tasks/<n>/{start/,prompt.txt}` and `score.py` (`reset` | `check` | `run -- <agent cmd>`).

## Commands

```bash
./check.sh [--codex]
python3 showdown/score.py reset && python3 showdown/score.py check
cd demo && python3 -m pytest -q   # exactly one test should fail
```

## Model / API facts

- Azure AI Foundry, one `gpt-6-luna` deployment for both uses.
- Students' agent: Chat Completions at `$AZURE_OPENAI_ENDPOINT/openai/v1/chat/completions`, header `api-key`. Requests with `tools` **must** include `"reasoning_effort": "none"`.
- Codex: Responses API via `~/.codex/config.toml`.
- Never commit `.env` or keys. Keys come from the infra repo (`dominique-biesmans-ae/ai-coding-agent-workshop-infra`).
