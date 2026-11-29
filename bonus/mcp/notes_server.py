"""A tiny MCP server for the bonus track (workshop/bonus/mcp.md).

It keeps team notes in notes.json next to this file and exposes two tools.
Your agent starts it as a subprocess and talks to it over stdin/stdout:

    python3 bonus/mcp/notes_server.py
"""

import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

NOTES = Path(__file__).with_name("notes.json")
server = MCPServer("team-notes")


def load():
    return json.loads(NOTES.read_text()) if NOTES.exists() else []


@server.tool()
def search_notes(query: str) -> str:
    """Search the team's notes. Returns every note whose text contains the query (case-insensitive)."""
    hits = [n for n in load() if query.lower() in n.lower()]
    return "\n".join(hits) if hits else "No notes found."


@server.tool()
def add_note(text: str) -> str:
    """Add a note for the whole team."""
    notes = load()
    notes.append(text)
    NOTES.write_text(json.dumps(notes, indent=2))
    return f"Saved. There are now {len(notes)} notes."


if __name__ == "__main__":
    server.run("stdio")
