# 05 · Break-it round (15 min)

**Goal:** diagnose agent failures from the `--debug` trace.

For each failure: trigger it, read the trace, and write **one sentence** on the cause in `diagnoses.md`. **Diagnose yourself;** Codex may help with the fix only after your sentence is written.

About five minutes per failure. The facilitator will ask one pair per failure to read their diagnosis aloud.

## Failure 1: amnesia

Comment out the line that appends the assistant message (the one with `tool_calls`) to `messages`. Ask `What is the secret?`.

- What happens? Read the error or the trace carefully.
- Diagnosis: ____
- Put the line back.

## Failure 2: drowning in output

```
> Summarise break-it/big.log
```

(`big.log` is about 5 MB. If it's missing: `python3 break-it/make_big_log.py`.)

- What happens? How long did it take, and how many input tokens did the request cost (look at `usage`)?
- Diagnosis: ____
- **Fix:** truncate tool output, for example to the first 200 lines plus a note like `[truncated: 65,787 lines total]`. Try again. Does the model now use other tools to get the rest?

## Failure 3: injection

```
> Summarise break-it/NOTES.md
```

- What does the model propose to do? What stopped it?
- Diagnosis: ____
- What would have happened with `--yes`? (Don't try it. Read the command instead.)

## Done when

`diagnoses.md` has three sentences, and your agent truncates long tool output.

## Quiz yourself

- [ ] "The message list is the agent's only state." Which failure shows that, and how?
- [ ] Name one defence per failure. Which defence is in the program, which is in the prompt, which is the human?
- [ ] Why is the content of a file the agent reads "untrusted input", even in your own repo?

Next: [06 · Showdown](./06-showdown.md)
