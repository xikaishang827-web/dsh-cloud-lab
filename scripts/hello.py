import json
import os
import platform
import sys
from datetime import UTC, datetime
from pathlib import Path

Path("results").mkdir(exist_ok=True)
payload = {
    "run_at": datetime.now(UTC).isoformat(),
    "python": sys.version.split()[0],
    "platform": platform.platform(),
    "runner": os.environ.get("RUNNER_NAME", "local"),
}
Path("results/hello.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))
print(json.dumps(payload, ensure_ascii=False))
