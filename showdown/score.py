"""Showdown: run your agent on five small tasks and count how many it solves.

    python showdown/score.py reset                 # fresh copies of all tasks in showdown/work/
    python showdown/score.py run -- python agent.py # reset, run your agent once per task, then score
    python showdown/score.py check                 # score whatever is in showdown/work/ now

`run` starts your agent inside each task folder as:
    <your command> --prompt "<task prompt>" --yes
so your agent needs a one-shot --prompt mode and a --yes flag that auto-approves commands.
Only use --yes here: the work folders are disposable copies.
"""

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASKS = HERE / "tasks"
WORK = HERE / "work"
TIMEOUT_SECONDS = 180


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=60)


def answer(folder):
    path = folder / "answer.txt"
    return path.read_text().strip() if path.exists() else ""


def check_fix_slugify(d):
    tests_untouched = (d / "test_slug.py").read_text() == (TASKS / "1-fix-slugify/start/test_slug.py").read_text()
    return tests_untouched and sh("python3 -m pytest -q", d).returncode == 0


def check_version_flag(d):
    r = sh("python3 greet.py --version", d)
    return r.returncode == 0 and r.stdout.strip() == "greet 1.0.0" and sh("python3 greet.py Ada", d).stdout.strip() == "Hello, Ada!"


def check_rename_function(d):
    no_old_name = "calc_total" not in sh("cat pricing.py cart.py invoice.py", d).stdout
    return no_old_name and sh("python3 -m pytest -q", d).returncode == 0


def check_find_constant(d):
    return answer(d).replace(" ", "") in {"app/net/settings.py=7", "./app/net/settings.py=7"}


def check_hello_script(d):
    if not (d / "hello.py").exists():
        return False
    output = sh("python3 hello.py", d).stdout.strip()
    return output == "sum=5050" and answer(d) == output


CHECKS = {
    "1-fix-slugify": check_fix_slugify,
    "2-version-flag": check_version_flag,
    "3-rename-function": check_rename_function,
    "4-find-constant": check_find_constant,
    "5-hello-script": check_hello_script,
}


def reset():
    shutil.rmtree(WORK, ignore_errors=True)
    for task in CHECKS:
        shutil.copytree(TASKS / task / "start", WORK / task, ignore=shutil.ignore_patterns(".keep"))
    print(f"Fresh tasks in {WORK.relative_to(Path.cwd()) if WORK.is_relative_to(Path.cwd()) else WORK}")


def run(agent_cmd):
    reset()
    for task in CHECKS:
        prompt = (TASKS / task / "prompt.txt").read_text().strip()
        print(f"\n=== {task}: {prompt}", flush=True)
        try:
            subprocess.run([*agent_cmd, "--prompt", prompt, "--yes"], cwd=WORK / task, timeout=TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired:
            print(f"(timed out after {TIMEOUT_SECONDS}s)")
    check()


def check():
    score = 0
    print()
    for task, fn in CHECKS.items():
        try:
            ok = (WORK / task).exists() and fn(WORK / task)
        except Exception as e:  # a broken task folder counts as a fail, not a crash
            ok = False
            print(f"  ({task}: {e})")
        score += ok
        print(f"{'PASS' if ok else 'FAIL'}  {task}")
    print(f"\nScore: {score}/{len(CHECKS)}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["reset"]:
        reset()
    elif args[:1] == ["check"]:
        check()
    elif args[:1] == ["run"] and "--" in args and args[args.index("--") + 1:]:
        run(args[args.index("--") + 1:])
    else:
        print(__doc__)
        sys.exit(1)
