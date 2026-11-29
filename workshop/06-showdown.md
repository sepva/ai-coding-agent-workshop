# 06 · Showdown (15 min)

**Goal:** see that the *harness* decides the result when the model stays the same.

Your agent needs `--prompt` and `--yes` from [04](./04-real-tools.md).

## Round 1

From the repo root:

```bash
python3 showdown/score.py run -- python3 $PWD/agent.py
```

It copies five tasks into `showdown/work/`, runs your agent once on each, and scores:

1. Fix the failing test in slugify.
2. Add a `--version` flag to a small script.
3. Rename a function and update its two callers.
4. Find which file defines `MAX_RETRIES` and report its value.
5. Create `hello.py`, run it, and report the output.

Write down your score. Look at the failures in the output: why did it fail?

## Tune (5 min)

You may change **only**:

- the system prompt
- the tool descriptions
- the truncation of tool output
- the round limit of your tool loop

Not the model, not the code of the tools, not the tasks.

## Round 2

Run the same command again. Write down your score.

## Wrap-up

> Your score went up without changing the model. What did you change, and why did it help?

Write one sentence. The facilitator collects them.
