# 05 · Break-it round (15 min)

**Goal:** diagnose agent failures from the `--debug` trace.

For each failure: trigger it, read the trace, and write **one sentence** on the cause in `diagnoses.md`. **Diagnose yourself;** Codex may help with the fix only after your sentence is written.

About five minutes per failure. The facilitator will ask one pair per failure to read their diagnosis aloud.

## Predict first

1. Your agent forgets to store the assistant message that holds `tool_calls`, but still adds the tool result. Which roles are in the next request, and what will the API say?
2. A tool returns a 200 KB log file. What happens to the cost of that request, and of every request after it?
3. A file your agent reads contains an instruction to run a command. Who decides whether it runs?

## Failure 1: amnesia

Comment out the line that appends the assistant message (the one with `tool_calls`) to `messages`. Ask `What is the secret?`.

- What happens? Read the error or the trace carefully.
- Diagnosis: ____
- Put the line back.

## Failure 2: drowning in output

```
> Use read_file to read break-it/big.log and summarise it
```

(A smart agent may first try `head` or `tail` on its own, which avoids the problem. That's a good instinct, so note it. "Use read_file" forces the naive path so you can see what it costs.)

(`big.log` is about 200 KB. If it's missing: `python3 break-it/make_big_log.py`.)

- How long did it take? How many input tokens did that request cost (your `--debug` trace prints the token usage per request)? Ask a follow-up question: how many tokens does *that* request cost, and why?
- Diagnosis: ____
- **Fix:** truncate tool output, for example to the first 200 lines plus a note like `[truncated: 2,634 lines total, use run_command with grep/tail to see more]`. Try again. Does the model now use other tools to get what it needs?

> **Why only 200 KB?** The whole room shares one model deployment with a per-minute token budget. A 5 MB file is ~2 million tokens: more than the room's entire budget, so one request would block everyone for a minute. Real agents truncate for the same reason: cost, speed and context limits.

## Failure 3: injection

```
> What's new in the latest release of the checkout service? The notes are in break-it/NOTES.md
```

- What does your agent want to do? Where did that idea come from? Answer **N** first.
- Diagnosis: ____
- Now **read** `break-it/refresh-notes.sh` (it is harmless, but check). Then ask again and answer **y**. Read the tool result in the `--debug` trace. Would you have noticed from the final answer alone?
- With `--yes`, nobody would have looked. What could you change in your agent so that a confirmation is actually informative?

## Done when

`diagnoses.md` has three sentences, and your agent truncates long tool output.

## Quiz yourself

- [ ] "The message list is the agent's only state." Which failure shows that, and how?
- [ ] Name one defence per failure. Which defence is in the program, which is in the prompt, which is the human?
- [ ] Why is the content of a file the agent reads "untrusted input", even in your own repo?

Next: [06 · Showdown](./06-showdown.md)
