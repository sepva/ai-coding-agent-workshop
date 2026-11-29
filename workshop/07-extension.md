# 07 · Extension (30–45 min, if there's time)

**Goal:** use your own agent as a tool, and meet one production topic.

## Your agent improves itself

Start your agent in the repo root (where `agent.py` lives) and ask:

```
> Add a search_files tool to yourself that searches file contents with ripgrep (rg).
```

Approve or refuse its commands as it goes. Restart it and use the new tool. Then read the diff (`git diff agent.py`): would you have written it the same way?

## Pick one topic

| Topic | The idea | Start with |
|---|---|---|
| **Compaction** | Past a size limit, summarise old messages into one and keep the recent ones. | When is "too big"? Count characters, or use `usage.prompt_tokens`. What must never be summarised away? |
| **MCP** | Load tools from an external server instead of hardcoding them. | Read <https://modelcontextprotocol.io>, use the `mcp` Python package to list a server's tools and turn them into your `tools` JSON. |
| **Sub-agents** | A second message list for a research subtask, returning only a summary. | Add a tool `research(question)` that runs your loop with a fresh `messages` list and read-only tools. |

## Further reading

- Streaming responses: print tokens as they arrive (`"stream": true`).
- Parallel tool calls: the model may return several `tool_calls` at once. Does your loop handle that already?
- Persistent memory across sessions: what would you save, and what goes stale?
- [Run your agent on a local model](./after-the-session/lm-studio.md): same code, different `base_url`.
