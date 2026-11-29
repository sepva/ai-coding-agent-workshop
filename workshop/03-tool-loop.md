# 03 · The tool loop (20 min)

**Goal:** your program does automatically what you did by hand in [01](./01-be-the-harness.md).

## Predict first

Your agent offers the model a `get_secret` tool. You type *"What is the secret?"* and wait until the answer is printed. How many HTTP requests does your program send **to the model API** in that time? Write the number down, and what each request is for.

## Build

### Step A: offer the tool

Send a `tools` list with `get_secret` on every request, plus `"reasoning_effort": "none"` (required on this model when you send tools). Same JSON as in exercise 01.

### Step B: the tool loop (you write this)

This is the heart of every coding agent. Write it yourself; ask `$hint` if stuck.

```
after the user message:
    repeat:
        response = call the model with messages + tools
        append the assistant message to messages        <- including tool_calls!
        if it has no tool_calls: print the content, stop
        for each tool call:
            run the tool
            append {"role": "tool", "tool_call_id": ..., "content": result}
```

Put a limit on it (for example 10 rounds) so a confused model can't loop forever.

### Step C: a `--debug` flag (Codex may write this)

With `--debug`, print every message as it is added, one line each:

```
[1] system     You are a helpful assistant...
[2] user       What is the secret?
[3] assistant  tool_calls: get_secret({}) id=call_1
[4] tool       call_1 -> "Key lime pie"
[5] assistant  The secret is Key lime pie.
```

Also print one line per HTTP request with its token usage from the response, for example:

```
    (request 2: 151 prompt tokens, 12 completion tokens)
```

You'll use this trace for the rest of the workshop. It's your x-ray.

## Understand it

Ask `What is the secret?` with `--debug` on, and paste the trace into a file `trace.txt`. **Annotate it by hand:**

- Mark each line **M** (the model wrote it) or **P** (your program wrote it).
- Mark where each HTTP request starts.
- Was your prediction right?

Check your annotation with `$explain-trace` in Codex, then `$quiz-me`.

## Done when

- `What is the secret?` returns your secret.
- `trace.txt` is annotated, and you know the number of requests (two).

## Common pitfalls

(These are also your troubleshooting guide.)

- **Not storing the assistant message with `tool_calls`.** The API rejects the next request (400), because a tool message must follow the call it answers.
- **Wrong or missing `tool_call_id`.**
- **Forgetting to call the model again after adding the tool result.** You print nothing, or `None`.
- **Several tool calls in one reply.** The model may ask for more than one tool at once (for example reading two files). Run them all and add one tool message per call, in order, before calling the model again.
- **`arguments` is a string.** It's JSON *inside* a string; `json.loads` it.
- **Missing `reasoning_effort: "none"`.** Error mentions reasoning or tools.
- **Only seeing `400 Bad Request`.** Print the response body: the API's `error.message` says exactly what's wrong.

## Quiz yourself

- [ ] What does the model's role in tool calling really consist of?
- [ ] Why do you call the model again after running the tool?
- [ ] In what order do the four message types appear, and which ones did your program write?
- [ ] What could go wrong without the round limit?

Next: [04 · Real tools](./04-real-tools.md)
