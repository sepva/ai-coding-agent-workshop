# After the session: run your agent on a local model

Everything you built talks the OpenAI Chat Completions format. Many local model servers speak it too, so your agent runs on your own laptop with only a different URL. It's a great way to *feel* how much the model matters, and how much the harness does.

Do this on your own machine; a codespace has no GPU.

## 1. Install LM Studio and get a model

1. Install [LM Studio](https://lmstudio.ai/).
2. Download a small model **with tool calling support** (look for the tool icon), for example a Qwen coder model around 7B. Bigger is much better, but needs much more RAM.
3. Chat with it in LM Studio. Turn on **Developer mode** and play with:
   - **Temperature** (0 = predictable, 1 = creative)
   - **Top P**
   - **Max tokens**

## 2. Start the local server

In LM Studio, start the server (usually `http://localhost:1234`). Turn on verbose logging to see every request your agent sends.

```bash
curl http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "<model id>", "messages": [{"role": "user", "content": "Hello, who are you?"}]}'
```

## 3. Point your agent at it

Change three things in your agent:

- Base URL: `http://localhost:1234/v1/chat/completions`
- No `api-key` header (or any dummy value)
- `model`: the id LM Studio shows

Small local models often **don't** support `reasoning_effort`; remove it if you get an error.

## What to look for

- Run the [showdown](../06-showdown.md) on the local model. How does the score compare to Azure?
- Some small models write a tool call as JSON in their text instead of in `tool_calls`. How would your agent have to change to support that? (The original C# version of this workshop did exactly that: <https://github.com/jovaneyck/ai-coding-agent>.)

## Quiz yourself

- [ ] Local model vs. cloud API: what are the trade-offs (cost, privacy, quality, speed)?
- [ ] When would you want temperature 0, and when higher?
- [ ] Why do so many servers copy the OpenAI API format?
