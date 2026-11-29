# 01 · Be the harness by hand (15 min, Codex off)

**Goal:** see with your own eyes that the model only *asks* for a tool call, and that a program (here: you) executes it.

Work in pairs. **No Codex in this exercise.** You'll use `curl`, `jq` and a text editor.

## Predict first

Write your answers down before you send anything:

1. You ask the model "What is the secret?" and give it a tool called `get_secret`. What will the reply contain?
2. Where does the secret come from?

## Step 1: send the first request

Save this as `req.json`. Replace `gpt-6-luna` if `$AZURE_OPENAI_DEPLOYMENT` says otherwise.

```json
{
  "model": "gpt-6-luna",
  "reasoning_effort": "none",
  "messages": [
    {"role": "user", "content": "What is the secret?"}
  ],
  "tools": [{
    "type": "function",
    "function": {
      "name": "get_secret",
      "description": "Gets the magical secret value",
      "parameters": {"type": "object", "properties": {}}
    }
  }]
}
```

Send it:

```bash
curl -s "$AZURE_OPENAI_ENDPOINT/openai/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d @req.json | jq .
```

> `"reasoning_effort": "none"` is required on this model whenever you send `tools`. Leave it out once to see the error.

## Step 2: read the reply

Find `choices[0].message`. It looks roughly like this:

```json
{"role": "assistant", "content": null, "tool_calls": [{
  "id": "call_abc123", "type": "function",
  "function": {"name": "get_secret", "arguments": "{}"}
}]}
```

There is no answer in it, only a **request**. Also look at `finish_reason` and `usage`.

## Step 3: be the tool

1. Make up a secret.
2. In `req.json`, append **two** messages to `messages`:
   - the assistant message from step 2, copied as-is
   - a tool message with your secret, using the **same id**:

   ```json
   {"role": "tool", "tool_call_id": "call_abc123", "content": "Key lime pie"}
   ```

3. Send it again.

Your request now holds three messages (user, assistant, tool). The reply is the fourth: the assistant's answer.

> Editing JSON by hand is fiddly (watch the commas). Stuck? This does step 3 for you, but only use it after trying:
> `jq --slurpfile r r1.json '.messages += [$r[0].choices[0].message, {role:"tool", tool_call_id:$r[0].choices[0].message.tool_calls[0].id, content:"Key lime pie"}]' req.json > req2.json`
> (save the first reply with `... | tee r1.json | jq .`)

## Try to break it (2 min, optional)

- Leave out the assistant message and keep only the tool message. What error do you get? Why does the API care?
- Use a wrong `tool_call_id`.
- Give a secret that's clearly a lie (`"The secret is: there is no secret"`). Does the model question it?

## Done when

- The second reply states your secret.
- Your pair can answer: **who ran the tool?** and **how many HTTP requests did this cost?**

## Quiz yourself

- [ ] Who actually executed `get_secret`: the model, Azure, or you?
- [ ] Why must the assistant message with `tool_calls` be sent back, even though the model wrote it?
- [ ] The model has no memory. How did it know what question the secret was answering?
- [ ] What are the four message roles you have now seen, and who writes each?

Next: [02 · Chat loop](./02-chat-loop.md)
