"""Extract rounded, unlabeled sequences of tool waits from the pinned public release."""

import gzip
import hashlib
import json
import math
import random
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from tool_times import SHA, SOURCE, positive

BASE = Path(__file__).resolve().parents[1] / "docs/capacity"


def sequences(path):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA:
            raise ValueError("Unexpected TraceLab release digest")
    sessions = defaultdict(list)
    with gzip.open(path) as f:
        for line in f:
            row = json.loads(line)
            for item in row.get("tools") or []:
                ms = item.get("tool_wall_latency_ms")
                if not positive(ms) or not item.get("emitted_at"):
                    continue
                stamp = datetime.fromisoformat(item["emitted_at"])
                if stamp.tzinfo is None:
                    raise ValueError("Need explicit timestamps")
                key = (row["provider"], row["user"], row["session_id"])
                sessions[key].append((stamp, min(60, math.ceil(ms / 1000))))
    pool = [v for v in sessions.values() if len(v) >= 36]
    rng = random.Random(4001)
    values = []
    for items in rng.sample(pool, 24):
        start = rng.randrange(len(items) - 35)
        items.sort(key=lambda pair: pair[0])
        values.append([t for _, t in items[start : start + 36]])
    return {
        "source": SOURCE,
        "sha256": SHA,
        "credit": "Kan Zhu et al. · SyFI TraceLab v0.0.2 · CC BY 4.0 · sampled positive wall durations in emission order, rounded up to seconds and capped at 60",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "eligible": len(pool),
        "seed": 4001,
        "sequences": values,
    }


if __name__ == "__main__":
    data = sequences(Path(sys.argv[1]))
    (BASE / "waits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    )
    print(
        data["eligible"],
        "eligible sessions,",
        sum(map(sum, data["sequences"])),
        "rounds",
    )
