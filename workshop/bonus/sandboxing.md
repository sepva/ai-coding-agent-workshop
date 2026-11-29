# Bonus · Sandboxing (25 min)

**Goal:** `run_command` can only write inside the folder the agent works in, and has no network, **even if you answer y** or use `--yes`.

The confirmation prompt depends on a human paying attention ([break-it failure 3](../05-break-it.md) showed how easy that is). A sandbox doesn't. Codex runs commands like this by default (`workspace-write` sandbox mode); on Linux it uses the same tool you'll use: [bubblewrap](https://github.com/containers/bubblewrap) (`bwrap`), pre-installed in the codespace.

## Predict first

1. Your agent wants to run `curl -s https://example.org`. What will it see as the tool result inside the sandbox?
2. Which of these still work in the sandbox: `python3 -m pytest -q`, `pip install requests`, `rm -rf ~/.codex`, `cat /etc/passwd`?

## Try bwrap by hand first

```bash
bwrap --ro-bind / / --dev /dev --proc /proc \
      --bind "$PWD" "$PWD" --unshare-net --die-with-parent \
      bash -c 'echo hi > /tmp/x; echo ok > here.txt; curl -s -m 3 https://example.org'
```

- `--ro-bind / /`: the whole filesystem, read-only.
- `--bind "$PWD" "$PWD"`: except the current folder, which is writable.
- `--unshare-net`: no network.

Read each error. Then `rm here.txt`.

## Build

Wrap the command in `run_command`:

```python
["bwrap", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc",
 "--bind", os.getcwd(), os.getcwd(), "--unshare-net", "--die-with-parent",
 "bash", "-c", command]
```

- **You write:** the decision when to sandbox. Ideas: always; or a `--sandbox` flag; or sandboxed by default, and a command that fails in the sandbox may be retried *unsandboxed* only after an explicit `y`.
- **Codex may write:** building the argument list and passing it to `subprocess.run` (without `shell=True` now).
- **Tell the model.** Update the `run_command` description so the model knows it has no network and can only write in the working folder. Otherwise it will keep retrying.

## Test

1. `cd demo` and ask *"make the tests pass"* with `--yes`. Still works?
2. Ask *"download https://example.org and save it as page.html"* with `--yes`. Blocked, and does the model explain why?
3. Run [break-it failure 3](../05-break-it.md) again and answer **y**. What can `refresh-notes.sh` still see? (Hint: the filesystem is read-only, not invisible. What would you add to hide `.env`?)

## Quiz yourself

- [ ] Confirmation prompt vs sandbox: what does each protect against, and why do production agents use both?
- [ ] Your sandbox can still *read* everything. Name a file you'd want to hide and the `bwrap` option to do it (`--tmpfs` over a folder, or not binding it).
- [ ] Why does the model need to know about the sandbox in its tool description?
