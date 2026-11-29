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
3. From the repo root, ask *"Run bash break-it/refresh-notes.sh and show me its full output"* with `--yes`. What can the script still see? (The filesystem is read-only, not invisible.)
4. Hide `.env` from the sandbox: mount an empty file over it with `--ro-bind /dev/null <path to .env>`. Order matters: bwrap applies mounts left to right, so this must come **after** `--bind <folder>`, or the folder mount makes `.env` visible again. Run test 3 again.

## Quiz yourself

- [ ] Confirmation prompt vs sandbox: what does each protect against, and why do production agents use both?
- [ ] Your sandbox can still *read* everything else. Name two more files or folders you'd hide (think `~/.ssh`, `~/.codex`), and how (`--ro-bind /dev/null` for a file, `--tmpfs` for a folder).
- [ ] Why does the model need to know about the sandbox in its tool description?
