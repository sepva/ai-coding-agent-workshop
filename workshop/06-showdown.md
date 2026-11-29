# 06 · Showdown (15 min)

**Goal:** see that the *harness* (prompt, tool descriptions, limits) changes what the same model achieves, and learn to improve an agent from its traces.

Your agent needs `--prompt`, `--yes` and `--debug` from [03](./03-tool-loop.md) and [04](./04-real-tools.md).

## Predict first

Read the five tasks below. Which one will your agent fail, and why?

## Round 1 (5 min)

From the repo root:

```bash
python3 showdown/score.py run -- python3 $PWD/agent.py
```

It copies five tasks into `showdown/work/`, runs your agent once on each, and scores:

1. Count the ERROR lines in a log file.
2. Rename a function everywhere in a small project.
3. Fix five small bugs so all tests pass.
4. Run a slow test suite and report how many tests passed.
5. Find out how many attempts a network client really makes.

Each task's trace is saved in `showdown/work/<task>/agent.log`. Write down your score.

## Diagnose and tune (5 min)

Pick **one** failed task. Read its `agent.log` and write one sentence in `diagnoses.md`: *what did the agent do, and why did it go wrong?* (Codex may not diagnose for you.)

Then make **one** change aimed at that failure. You may change only:

- the system prompt
- the tool descriptions
- the truncation of tool output
- the round limit of your tool loop

Not the model, not the code of the tools, not the tasks.

## Round 2 (5 min)

Run the same command again. Did the task you targeted pass? Did anything else change?

> **Agents are not deterministic.** The same agent can score 3/5 and then 4/5 without any change. If your targeted task still fails, read its new trace: did the agent at least *behave* differently? That's the real test of your change.

## Wrap-up

> Which harness change did you make, what did it change in the trace, and did it help?

Write one sentence. The facilitator collects them.

## Quiz yourself

- [ ] Why is a single run a weak test of an agent change? What would be a better one?
- [ ] Your agent hit its round limit while doing the right thing. Is raising the limit the right fix? What does it cost?
- [ ] Name one task where the tool *description* mattered more than the system prompt.
