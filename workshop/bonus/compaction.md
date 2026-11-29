# Bonus · Compaction (20 min)

**Goal:** when the conversation gets long, your agent replaces old messages with a summary, so it keeps working and each request stays cheap.

## Predict first

1. Ten turns in, which messages can you safely summarise, and which must you keep exactly as they are?
2. Is a summary written by the model itself trustworthy? What could it drop?

## Build

1. After every model call, read `usage.prompt_tokens` from the response. Codex may change `call_model` to return it.
   Simplest safe place to compact: just **before** adding a new user message, and cut at a user message. A user message never sits in the middle of a tool call and its results.
2. When it passes a limit (use something small for testing, for example 4,000 tokens):
   - Keep the system message and the last few messages.
   - Ask the model, in a **separate** request, to summarise the messages in between: decisions, file names, open tasks.
   - Replace them with one message, for example `{"role": "user", "content": "Summary of the conversation so far: ..."}`.
3. Print `[compacted: 23 messages -> 1 summary]` with `--debug`.

- **You write:** which messages to keep, and what goes into the summary request.
- **Watch out:** never split an assistant message with `tool_calls` from its tool results. The API rejects that (you saw it in exercise 01).

## Test

Make the limit configurable (for example `COMPACT_AT_TOKENS=4000 python3 agent.py --debug`), then:

1. *"Use read_file to read break-it/big.log and tell me which services appear in it."* (Forcing `read_file` puts 200 truncated lines in the context. If the agent uses `grep` instead, the conversation stays small and nothing gets compacted.)
2. *"Which latency was the highest you saw?"*
3. *"What services did you list in your first answer?"*

In the trace: did compaction happen, and how often? Does the agent still remember its first answer?

## Quiz yourself

- [ ] Why must compaction keep tool calls and their results together?
- [ ] What's lost in a summary that a later question might need? How would you limit the damage?
- [ ] Compaction vs truncating tool output (exercise 05): which problem does each solve?
