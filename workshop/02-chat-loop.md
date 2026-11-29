# 02 · Chat loop, history and system prompt (15 min)

**Goal:** a terminal chat program, `agent.py`, that remembers the conversation and follows a system prompt.

Codex is on from now. Tell it: *"I'm on workshop/02-chat-loop.md."*

## Predict first (prediction card)

Write these down; you'll check them at the end.

1. "I tell it my name, then ask for my name in a new message. **Without** history it answers: ____"
2. "With a pirate system prompt, the list I send on turn 3 holds ____ messages."

## Build: three small steps, test each one

Put everything in `agent.py` in the repo root. Use `httpx` (pre-installed) and plain dicts so you can see the JSON. Endpoint, key and deployment come from the environment (`os.environ[...]`), already loaded from `.env`.

### Step A: the loop

```
while True:
    text = input("> ")
    if text == "exit": break
    reply = call_model([{"role": "user", "content": text}])
    print(reply)
```

- **You write:** the loop and the `messages` list.
- **Codex may write:** `call_model` (the HTTP POST) if you ask, but read every line of it.

✅ Test: `Say "hello world"` → the reply contains hello world.

### Step B: history

Keep one `messages` list for the whole session. Add the user message before the call **and** the assistant's reply after it.

- **You write:** this part. It's two lines; don't let Codex do it.

✅ Test: `My name is John`, then `What was my name again?` → John.

### Step C: system prompt

Make the first message `{"role": "system", "content": ...}`. Load it from `system_prompt.md` so you can tweak it without changing code. For the test, use a pirate:

```
You are a helpful assistant who always talks like a pirate.
```

✅ Test: `Hi there!` → clearly pirate speak.

## Understand it

1. **Check your predictions.** Add a temporary `print(len(messages))` before each call. Was your number for turn 3 right?
2. **Teach-back with your neighbour:** explain why the model forgot the name before you added history. The neighbour may only ask "why?" (at least three times).
3. In Codex: `$quiz-me`.

## Done when

All three tests pass, and both of you did a teach-back.

## Common pitfalls

- Only storing user messages: the model sees questions without its own answers.
- Creating the list *inside* the loop: history is wiped every turn.
- Putting the system prompt at the end, or adding it every turn.

## Quiz yourself

- [ ] Why must you send the entire conversation with every request?
- [ ] What happens to token usage (and cost) as the conversation grows? Name one way to limit it.
- [ ] If you remove the system message on turn 4, will the model still talk like a pirate? Why might it, partly?
- [ ] Can a user message override the system prompt? What does that mean for security?
- [ ] Same prompt twice, same answer? Why (not)?

Next: [03 · Tool loop](./03-tool-loop.md)
