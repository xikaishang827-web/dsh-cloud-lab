import json
import platform
import sys
from datetime import UTC, datetime
from pathlib import Path


def collatz_steps(n: int) -> int:
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


rows = [{"n": n, "steps": collatz_steps(n)} for n in range(1, 11)]
payload = {
    "run_at": datetime.now(UTC).isoformat(),
    "python": sys.version.split()[0],
    "platform": platform.platform(),
    "collatz": rows,
}
Path("results").mkdir(exist_ok=True)
Path("results/demo.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))
print(json.dumps(payload, ensure_ascii=False))
