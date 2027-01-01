"""Extract anonymous timing counts only from the pinned public SyFI trace."""

import gzip
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

SOURCE = "https://github.com/uw-syfi/TraceLab/releases/download/v0.0.2/syfi_coding_trace.jsonl.gz"
SHA = "11ce51ec0a25e3d1d95b025bca2f7d1647e47571eb7cc968acd5fc64d4b4fb65"
FOLDER = Path(__file__).resolve().parents[1] / "docs/workflows"


def positive(v):
    return isinstance(v, (float, int)) and math.isfinite(v) and v > 0


def summarize(path):
    with path.open("rb") as inp:
        if hashlib.file_digest(inp, "sha256").hexdigest() != SHA:
            raise ValueError("TraceLab release digest mismatch")
    records = count = same = 0
    bins = {"wall": Counter(), "effective": Counter()}
    stats = {}
    with gzip.open(path) as f:
        for line in f:
            records += 1
            for tool in json.loads(line).get("tools") or []:
                count += 1
                wall = tool.get("tool_wall_latency_ms")
                internal = tool.get("tool_internal_latency_ms")
                effective = wall if internal is None else internal
                same += int(positive(wall) and positive(effective))
                for channel, ms in [("wall", wall), ("effective", effective)]:
                    if positive(ms):
                        bins[channel][min(301, math.ceil(ms / 1000))] += 1
    for channel, tally in bins.items():
        n = sum(tally.values())
        values = [tally[i] for i in range(1, 302)]
        stats[channel] = {
            "positive": n,
            "excluded": count - n,
            "one_second_or_less": values[0],
            "over_60_seconds": sum(values[60:]),
            "over_300_seconds": values[-1],
            "histogram": values,
        }
    return {
        "source": SOURCE,
        "credit": "SyFI TraceLab v0.0.2, Kan Zhu et al. · CC BY 4.0 · adapted to aggregate, rounded duration counts",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "sha256": SHA,
        "steps": records,
        "tools": count,
        "both_positive": same,
        "bins": "Indices 0..299 cover (i, i+1] seconds. Index 300 covers calls longer than 300 seconds.",
        **stats,
    }


if __name__ == "__main__":
    result = summarize(Path(sys.argv[1]))
    (FOLDER / "timings.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    )
