# 07 · Bonus tracks (30–45 min, or after the session)

Your agent works. Production agents like Codex, Claude Code and Copilot add a handful of ideas on top of the same loop. Each track below adds one of them to **your** agent, in 15–30 minutes. Pick one or two; they are independent.

Same rules as before: predict first, you write the core, Codex writes plumbing, `$quiz-me` at the end. With `$start`, Codex guides you through the track you pick.

## Warm-up: your agent improves itself (10 min)

Start your agent in the repo root (where `agent.py` lives) and ask:

```
> Add a search_files tool to yourself that searches file contents with ripgrep (rg).
```

Approve or refuse its commands as it goes. Restart it and use the new tool. Read the diff (`git diff agent.py`): would you have written it the same way? What did it get wrong about its own code?

## Tracks

| Track | You add | What it teaches | Real-world version |
|---|---|---|---|
| [Context files](./bonus/context-files.md) | Read `AGENTS.md` from the working folder into the system prompt | How a repo "configures" an agent | `AGENTS.md` (Codex), `CLAUDE.md` (Claude Code) |
| [Skills](./bonus/skills.md) | Load instructions on demand with a `load_skill` tool | Progressive disclosure: cheap context, rich behaviour | Agent Skills (`SKILL.md`) in Codex, Claude Code, Copilot |
| [MCP](./bonus/mcp.md) | Load tools from an external server instead of hardcoding them | A standard plug for tools | Model Context Protocol |
| [Sandboxing](./bonus/sandboxing.md) | Run commands in a sandbox: no network, writes only in the working folder | Defence that doesn't depend on the model behaving | Codex sandbox modes, Claude Code sandbox |
| [Compaction](./bonus/compaction.md) | Summarise old messages when the conversation gets long | Context windows are finite; cost grows each turn | `/compact`, auto-compaction |
| [Sub-agents](./bonus/sub-agents.md) | A `research` tool that runs a second agent with its own message list | Keeping the main context clean | Sub-agents / task tools |

## Further reading

- Streaming: print tokens as they arrive (`"stream": true`).
- Hooks: run your own code before or after every tool call (logging, blocking, formatting).
- Persistent memory across sessions: what would you save, and what goes stale?
- [Run your agent on a local model](./after-the-session/lm-studio.md): same code, different `base_url`.
