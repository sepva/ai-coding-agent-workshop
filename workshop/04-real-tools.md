# 04 · Real tools (25 min)

**Goal:** your agent fixes the failing test in [`demo/`](../demo) on its own, from the prompt *"make the tests pass"*.

## Predict first

1. Which tools will the model call, in which order, to fix a failing test it has never seen?
2. Why would agents *edit* a file by replacing a snippet instead of rewriting the whole file?

## First: a coding-agent system prompt

Replace the pirate in `system_prompt.md` with a prompt for a coding agent. At least: what it is for, that it runs on Linux in the current folder, and that it should check its work (for example by running the tests). Keep it short; you'll tune it in the showdown.

## The four tools

The tool **definitions** (name, description, JSON schema for parameters) are core: write them yourself. The tool **implementations** are plain Python; Codex may help with them.

| Tool | Parameters | Returns |
|---|---|---|
| `read_file` | `path` | the file contents |
| `list_files` | `path` (folder, default `.`) | one path per line (or use `rg --files`) |
| `edit_file` | `path`, `old`, `new` | `OK` or an error string |
| `run_command` | `command` | exit code + stdout + stderr |

### `edit_file`

```json
{"path": "slug.py", "old": "return text", "new": "return text.strip(\"-\")"}
```

- Fails when `old` is found zero times, or more than once. Return an error, don't crash.
- With `old` empty and a file that doesn't exist, create the file with `new`.

### Errors are tool results

Never raise out of a tool. Return the error as the tool's content, for example:

```
Error: 'old' text not found in slug.py
```

The model reads it and tries again. That's half the magic of agents.

### `run_command` asks first

Before running any command, print it and ask:

```
Run "python3 -m pytest -q"? [y/N]
```

Anything other than `y` returns `Error: the user declined to run this command` to the model.

Add two more flags now (Codex may write them). You need them for the showdown:
- `--prompt "..."` runs one prompt without the REPL.
- `--yes` auto-approves commands. Only use it in `showdown/work/`.

## Understand it

1. `cd demo` and run your agent with `--debug`: *"make the tests pass"*. Count the requests. Compare with your prediction.
2. **Safety test:** from the repo root (`cd ..`), ask your agent to delete the `demo/` folder and answer `N`. Which line in the trace shows the model asked? What did it do after your refusal?
3. `$quiz-me`

## Done when

- `cd demo && python3 -m pytest -q` passes after your agent's run (then `git checkout demo/` to reset it).
- The delete request was stopped by your confirmation.

## Common pitfalls

- Running commands in the wrong folder: your tools work relative to where you start the agent.
- Not capturing stderr: pytest failures show up there.
- A command that never ends (a server, `python3` without args). Use a timeout (e.g. 30 s) in `subprocess.run`.
- Vague tool descriptions. The model only knows what the description tells it.

## Quiz yourself

- [ ] Why does `edit_file` fail when `old` occurs twice instead of replacing both?
- [ ] Why return errors as tool results instead of raising?
- [ ] Why is `run_command` more dangerous than `read_file` and `edit_file` combined?
- [ ] Your agent has `run_command`. Does it still need `read_file`? Argue both sides.

Next: [05 · Break it](./05-break-it.md)
