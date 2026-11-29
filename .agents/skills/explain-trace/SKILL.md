---
name: explain-trace
description: Help the student read a --debug trace of their agent message by message. Use when the student pastes a trace or says "explain my trace" or "why did my agent do this".
---

# Explain trace

The goal is that the **student** labels the trace; you check their labels.

1. Ask the student to paste the `--debug` output (or point to a file with it).
2. Number the messages if they are not numbered.
3. For each message, ask the student two things before saying anything yourself:
   - Who wrote it: the model, or their program?
   - Did this message go over the wire in a request, come back in a response, or both?
4. Confirm or correct each label in one sentence. Pay attention to the common misconceptions:
   - "The model ran the tool." No: the program ran it; the model only asked for it in `tool_calls`.
   - "The model remembers the earlier turn." No: the program sent the whole list again.
   - "The tool result is from the user." No: it has role `tool` and a `tool_call_id` matching the request.
5. End by asking: how many HTTP requests did this exchange cost, and how many tokens went in on the last one compared to the first? Why?

Do not diagnose a failure in `break-it/` for them; ask what they think the trace shows first.
