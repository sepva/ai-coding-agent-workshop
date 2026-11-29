# How we use Codex in this workshop

You may use a coding agent (Codex) to build your coding agent. That is the point: you will see from the inside what you are building from scratch.

But there is a catch. In a 2026 study by Anthropic, developers who **delegated** to an AI scored 39% on a quiz afterwards. Developers who **generated code and then asked questions until they understood it** scored 86%. Pasting an error and accepting the fix scored worst: 24%. Same tool, very different results. ([source](https://www.anthropic.com/research/AI-assistance-coding-skills))

So we use Codex as a **tutor that types fast**, not as a vending machine.

## The working agreement

| You | Codex |
|---|---|
| Write the core: the loop, the message list, the tool JSON, picking which tool to run | Writes plumbing: flags, `.env`, printing, subprocess and file helpers, tests |
| Predict before you run | Asks you to predict before it writes code |
| Explain every change to your neighbour | Explains every diff in three sentences, then asks you one question |
| Write the diagnosis in the break-it round | Helps with the fix **after** your diagnosis |

The rules live in [`AGENTS.md`](../AGENTS.md), which Codex reads at start-up. You *can* delete it. Please don't: you are only cheating yourself out of the thing you came for.

## Starting Codex

```bash
codex            # interactive, in the repo root
```

Prefer clicking? The Codex extension in VS Code (in the codespace's sidebar) uses the same rules and skills.

Type `$start` and Codex guides you through the exercises in order, and remembers where you were. Or work on your own and start each exercise by telling it where you are: *"I'm on workshop/02-chat-loop.md."*

## Skills to call

Type these in Codex:

| Skill | When |
|---|---|
| `$start` | Begin, or pick up where you left off. Guides you through everything. |
| `$hint` | You are stuck. Each call goes one level deeper, but never gives the full solution. |
| `$explain-trace` | You have a `--debug` trace and want to check you read it right. |
| `$quiz-me` | You think you are done with an exercise. Do it before moving on. |

## Red flags that you are delegating, not learning

- You can't say what the last diff did without scrolling back.
- You pasted an error into Codex without reading it first.
- Your neighbour asks "why?" and your answer is "Codex did it".

If you notice one, stop, re-read your own code top to bottom, and run `$quiz-me`.
