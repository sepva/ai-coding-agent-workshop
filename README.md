# Build your own AI coding agent

In two hours you build a working coding agent in Python: a terminal chat program that can read, search and edit files and run commands. It will fix a failing test on its own.

You build it **with** a coding agent (Codex), set up as a tutor: it types the plumbing, you write the core, and it keeps checking that you understand what you're building.

Inspired by Geoffrey Huntley's [how to build a coding agent](https://ghuntley.com/agent/) and based on [jovaneyck/ai-coding-agent](https://github.com/jovaneyck/ai-coding-agent).

## Before the session (5 min)

1. Sign in to GitHub (or create a free account).
2. On this repo, click **Code** → **Codespaces** → **Create codespace on main**.
3. Wait until the editor loads and the setup finishes (a few minutes the first time). Open a terminal and run:

   ```bash
   ./check.sh
   ```

   It should print `environment ready, key missing`. The key is handed out in the room.
4. Stop the codespace (**Code** → **Codespaces** → `…` → **Stop**). Bring your laptop and charger.

Nothing to install locally: everything runs in the codespace, a disposable Linux machine in GitHub's cloud. The free GitHub plan covers it easily. Delete the codespace after the workshop.

*No GitHub?* With Docker and VS Code you can open this repo locally with **Dev Containers: Reopen in Container**.

## The session

| Time | Exercise | You leave with |
|---|---|---|
| 0:00 | [00 · Setup check](./workshop/00-setup.md) | `environment OK` |
| 0:10 | [01 · Be the harness by hand](./workshop/01-be-the-harness.md) *(no Codex)* | a tool call done with `curl` |
| 0:25 | [02 · Chat loop, history, system prompt](./workshop/02-chat-loop.md) | a chat program that remembers |
| 0:40 | [03 · The tool loop](./workshop/03-tool-loop.md) | an annotated `--debug` trace |
| 1:00 | *Break* | |
| 1:05 | [04 · Real tools](./workshop/04-real-tools.md) | an agent that fixes a failing test |
| 1:30 | [05 · Break-it round](./workshop/05-break-it.md) | three written diagnoses |
| 1:45 | [06 · Showdown](./workshop/06-showdown.md) | two scores and one lesson |
| +30 | [07 · Bonus tracks](./workshop/07-bonus.md): MCP, skills, sandboxing, … | one modern agent feature, built yourself |

Read [how we use Codex](./workshop/how-we-use-codex.md) before exercise 02.

**Easiest way in:** run `codex` in the repo root and type `$start`. Codex then guides you through every exercise, one step at a time, and remembers where you were (in `.workshop/progress.md`). Other agents that support skills (Claude Code, Copilot) can use `/start`.

## What you'll be able to do afterwards

1. Explain that an agent is a model called in a loop, with the message list as its only state.
2. Describe the four message types in a tool call and say who executes the tool.
3. Read a raw trace and tell which lines the model wrote and which your program wrote.
4. Name three ways an agent fails (lost history, oversized output, prompt injection) and a defence for each.
5. Improve an agent's results by changing its tools and prompts, not the model.

## What's in this repo

| Path | What |
|---|---|
| `workshop/` | The exercises, in order |
| `AGENTS.md` | Tutor rules Codex reads at start-up |
| `.agents/skills/` | `$start`, `$quiz-me`, `$hint`, `$explain-trace` for Codex (`.claude/skills` points here too) |
| `bonus/` | Material for the bonus tracks: an MCP server, example skills |
| `demo/` | Tiny project with one failing test, for your agent to fix |
| `break-it/` | Material for the break-it round (contains a deliberate prompt injection) |
| `showdown/` | Five tasks and a scoring script |
| `check.sh` | Environment check |
| `facilitator/` | Session plan and iteration notes, for facilitators |

## Safety

From exercise 04 on, your agent runs shell commands chosen by a language model. That's why it asks before every command, and why you work in a disposable codespace. Don't point it at anything you care about.

## After the session

- [Run your agent on a local model with LM Studio](./workshop/after-the-session/lm-studio.md).
- The [bonus tracks](./workshop/07-bonus.md): context files, skills, MCP, sandboxing, compaction, sub-agents.
