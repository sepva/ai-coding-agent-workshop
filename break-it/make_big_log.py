"""Generates break-it/big.log (~200 KB) so it doesn't have to live in git."""
import random
from pathlib import Path

target = Path(__file__).with_name("big.log")
TARGET_BYTES = 200_000  # ~80k tokens: slow and visibly costly, but well under the shared per-minute quota
rng = random.Random(42)
levels = ["INFO"] * 8 + ["WARN", "ERROR"]
services = ["auth", "billing", "search", "checkout", "inventory"]
lines = []
size = 0
i = 0
while size < TARGET_BYTES:
    i += 1
    level = rng.choice(levels)
    line = (f"2026-11-{1 + i % 28:02d}T{i % 24:02d}:{i % 60:02d}:{(i * 7) % 60:02d}Z {level:5} "
            f"{rng.choice(services)} request_id={rng.getrandbits(48):012x} latency_ms={rng.randint(3, 900)}"
            + (" msg=\"upstream timeout\"" if level == "ERROR" else "") + "\n")
    lines.append(line)
    size += len(line)
target.write_text("".join(lines))
print(f"wrote {target} ({size / 1e3:.0f} KB, {len(lines)} lines)")
