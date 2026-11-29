# Bonus · Sub-agents (25 min)

**Goal:** your agent hands a research question to a **second agent** with a fresh message list and read-only tools, and gets back only a short answer.

The main conversation stays small and focused: twenty file reads happen in the sub-agent's context, not yours.

## Predict first

1. The main agent asks a sub-agent "where is MAX_RETRIES set?". What ends up in the main agent's message list: the sub-agent's file reads, or only its answer?
2. Why give the sub-agent read-only tools?

## Build

1. Turn your tool loop into a function: `run_agent(messages, tools, max_rounds) -> final text`. (It's your core, so you do this refactor; it's mostly moving code.)
2. Add a tool `research(question)`. Its implementation calls `run_agent` with:
   - a new message list: a short system prompt ("You are a research assistant. Answer in at most 5 lines.") and the question
   - only `read_file` and `list_files` (and `search_files` if you added it)
3. Return the sub-agent's final text as the tool result.
4. With `--debug`, indent the sub-agent's trace lines so you can tell the two apart.

## Test

```bash
cd showdown/tasks/5-runtime-value/start
python3 /workspaces/<repo>/agent.py --debug
> Use research to find out how many attempts fetch makes for one URL.
```

Compare the main agent's message count with and without `research`.

## Quiz yourself

- [ ] What does the main agent lose by only seeing the sub-agent's summary?
- [ ] How could a sub-agent run in parallel with the main agent, and what would you need to change?
- [ ] Which of your tools should a sub-agent never get, and why?
