# Bonus · Skills (25 min)

**Goal:** your agent knows *that* a skill exists from one line, and loads the full instructions only when it needs them.

That's **progressive disclosure**: 50 skills cost 50 short lines in the system prompt, not 50 pages. Codex, Claude Code and Copilot all use the same format: a folder with a `SKILL.md` that starts with a `name` and `description`. The `$quiz-me` you've been using is one.

Two example skills are ready in [`bonus/agent-skills/`](../../bonus/agent-skills): `release-notes` and `haiku-commit`.

## Predict first

1. Your system prompt lists `haiku-commit: Write a git commit message as a haiku`. The user asks "commit my changes". How does the model get the full instructions?
2. How many requests does that cost compared with putting every skill's full text in the system prompt? Which is cheaper over a whole session?

## Build

1. At start-up, scan `bonus/agent-skills/*/SKILL.md`. Find that folder relative to `agent.py` (`Path(__file__).parent / "bonus" / "agent-skills"`), not relative to the current folder: the test below runs your agent from another folder. Read only the frontmatter: `name` and `description`.
2. Add one line per skill to the system prompt, under a heading like `## Skills (call load_skill to use one)`.
3. Add a tool `load_skill(name)` that returns the body of that `SKILL.md`.

- **You write:** the `load_skill` tool definition, and how the skill list enters the system prompt.
- **Codex may write:** parsing the frontmatter (`---` … `---`).

## Test

In a scratch git repo:

```bash
mkdir -p /tmp/skilltest && cd /tmp/skilltest && git init -q && echo hi > a.txt && git add a.txt
python3 /workspaces/<repo>/agent.py --debug
> suggest a commit message for my staged changes
```

The trace should show `load_skill({"name":"haiku-commit"})` *before* the haiku. Then try *"write release notes for this repo"*.

Bonus: write your own skill (for example the house style for Python docstrings) and check that the agent picks it up without changing any code.

## Quiz yourself

- [ ] Why do skills only put the description in the system prompt?
- [ ] What makes a good skill description? Rewrite one of the two so it triggers more reliably.
- [ ] Skills, tools and `AGENTS.md` all change behaviour. When would you use which?
