# 00 · Setup check (10 min)

**Goal:** a terminal that prints `environment OK`, and a first look at what you will build.

## Watch

The facilitator runs a finished agent on [`demo/`](../demo) with the prompt *"make the tests pass"* and `--debug` on. Watch for:

- How many times does it call the model?
- Which actions does it take: list files, read, edit, run tests?
- Who decides to run the tests: the model or the program?

It is about 200 lines of Python. You will have one by the end.

## Do

1. Open your codespace (see the README if you haven't yet).
2. Paste the key from the room into `.env`:

   ```
   AZURE_OPENAI_API_KEY=<the key>
   ```

3. Open a **new** terminal (so it loads `.env`) and run:

   ```bash
   ./check.sh --codex
   ```

## Done when

```
environment OK
codex OK
```

| You see | Fix |
|---|---|
| `environment ready, key missing` | Key not in `.env`, or you didn't open a new terminal. |
| `model call failed: HTTP 401` | Key typo. Copy it again, no spaces. |
| `model call failed: HTTP 404` | Endpoint or deployment name wrong in `.env`; ask the facilitator. |
| `missing tool: ...` | The codespace didn't finish setting up. Run `bash .devcontainer/post-create.sh`. |
| `codex failed` | Run `bash scripts/configure-codex.sh`, open a new terminal, try again. |

Then read [how we use Codex](./how-we-use-codex.md) (2 minutes).

Next: [01 · Be the harness](./01-be-the-harness.md)
