# Bonus · MCP (30 min)

**Goal:** your agent loads tools from an external **MCP server** at start-up, instead of you hardcoding each one.

The [Model Context Protocol](https://modelcontextprotocol.io) is a standard plug for tools: one server (GitHub, a database, Jira…) works in every agent that speaks MCP. You'll write the **client** side. A small server is ready: [`bonus/mcp/notes_server.py`](../../bonus/mcp/notes_server.py) keeps team notes and offers `search_notes` and `add_note`.

The `mcp` Python package (version 2) is pre-installed. Careful: many tutorials online use version 1 (`FastMCP`, `ClientSession`); the code below is version 2.

## Predict first

1. Your agent starts the server as a subprocess. Who decides which tools exist now: you, the model, or the server?
2. What has to happen to an MCP tool description before you can put it in your `tools` list for the model?

## Build

Talking to the server (Codex may write this plumbing; ask it to keep it small):

```python
import asyncio
from pathlib import Path

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(
    command="python3", args=[str(Path(__file__).parent / "bonus" / "mcp" / "notes_server.py")]
)  # path relative to agent.py, so it works from any folder

async def list_mcp_tools():
    async with Client(SERVER) as client:
        return (await client.list_tools()).tools        # each has .name, .description, .input_schema

async def call_mcp_tool(name, args):
    async with Client(SERVER) as client:
        result = await client.call_tool(name, args)     # result.content[i].text, result.is_error
        return "\n".join(c.text for c in result.content)
```

(Starting the server per call costs about a second each time, but it's simple. Keeping one connection open is a nice next step.)

At start-up, `asyncio.run(list_mcp_tools())` gives you the list once.

**You write:**

1. Turn each MCP tool into an entry in your `tools` list. Compare the fields: `name`, `description`, `input_schema` vs your `function.parameters`.
2. In your tool dispatch: if the name belongs to an MCP tool, call `asyncio.run(call_mcp_tool(name, args))`. If `result.is_error` is true, return the text as an error, so the model knows the call failed.

## Test

```
> What do our team notes say about deploys?
> Add a note: the demo slugify bug was fixed by the agent.
> Search the notes for slugify.
```

The trace shows `search_notes` and `add_note`, which you never wrote. Reset with `git checkout bonus/mcp/notes.json`.

Then add a tool to the **server** (for example `count_notes`), restart your agent, and use it, without touching `agent.py`.

## Quiz yourself

- [ ] What's the difference between an MCP tool and a tool you wrote yourself, from the model's point of view?
- [ ] One of the notes contains a password hint. Which component should decide whether your agent may read it?
- [ ] Why is "any MCP server from the internet" a supply-chain risk, and what would you check before adding one?
