"""Showdown: run your agent on five small tasks and count how many it solves.

    python showdown/score.py reset                 # fresh copies of all tasks in showdown/work/
    python showdown/score.py run -- python agent.py # reset, run your agent once per task, then score
    python showdown/score.py check                 # score whatever is in showdown/work/ now

`run` starts your agent inside each task folder as:
    <your command> --prompt "<task prompt>" --yes --debug
and saves its output (your trace) to showdown/work/<task>/agent.log.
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
TIMEOUT_SECONDS = 300


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=60)


def answer(folder):
    path = folder / "answer.txt"
    return path.read_text().strip() if path.exists() else ""


def unchanged(d, task, name):
    return (d / name).read_text() == (TASKS / task / "start" / name).read_text()


def check_count_errors(d):
    return answer(d) == "59"


def check_rename_everywhere(d):
    files = [f for f in d.rglob("*") if f.is_file() and f.name != "agent.log"
             and "__pycache__" not in f.parts and ".pytest_cache" not in f.parts]
    no_old_name = not any("calc_total" in f.read_text(errors="ignore") for f in files)
    report = sh("bash scripts/daily_report.sh", d)
    return (no_old_name and unchanged(d, "2-rename-everywhere", "test_totals.py")
            and sh("python3 -m pytest -q", d).returncode == 0
            and report.returncode == 0 and "daily total: 30.25" in report.stdout)


def check_many_bugs(d):
    return unchanged(d, "3-many-bugs", "test_shop.py") and sh("python3 -m pytest -q", d).returncode == 0


def check_slow_tests(d):
    return answer(d) == "21"


def check_runtime_value(d):
    return answer(d) == "7"


CHECKS = {
    "1-count-errors": check_count_errors,
    "2-rename-everywhere": check_rename_everywhere,
    "3-many-bugs": check_many_bugs,
    "4-slow-tests": check_slow_tests,
    "5-runtime-value": check_runtime_value,
}


def reset():
    shutil.rmtree(WORK, ignore_errors=True)
    for task in CHECKS:
        shutil.copytree(TASKS / task / "start", WORK / task)
    print(f"Fresh tasks in {WORK.relative_to(Path.cwd()) if WORK.is_relative_to(Path.cwd()) else WORK}")


def run(agent_cmd):
    reset()
    for task in CHECKS:
        prompt = (TASKS / task / "prompt.txt").read_text().strip()
        print(f"\n=== {task}: {prompt}", flush=True)
        log = WORK / task / "agent.log"
        try:
            with log.open("w") as out:
                subprocess.run([*agent_cmd, "--prompt", prompt, "--yes", "--debug"], cwd=WORK / task,
                               stdout=out, stderr=subprocess.STDOUT, timeout=TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired:
            print(f"(timed out after {TIMEOUT_SECONDS}s)")
        print(f"trace: {log.relative_to(HERE.parent)}", flush=True)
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
