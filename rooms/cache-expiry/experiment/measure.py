#!/usr/bin/env python3
"""What the first request of a turn costs, by what came before it: a short
pause, a pause longer than the cache's life, a /clear, a compaction. Read from
the transcripts Claude Code keeps on your own machine; nothing leaves it.

    python3 measure.py                         the current directory's project
    python3 measure.py a.jsonl b.jsonl         these transcripts
    python3 measure.py --until 2026-12-14T20:50:00Z    ignore what came later
    python3 measure.py --write 8 --read 0.2 --output 20    US$ per million tokens

The default prices are the ones that fitted the costs the API reported for
claude-opus-5-5 with a one-hour cache in December 2026; give your model's.
Uncached input (a few tokens a request) is priced like a cache write.
Standard library only.
"""
import argparse
import glob
import json
import os
import re
import statistics
import sys
from datetime import datetime

HOUR = 3600


def when(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()


def opening(entry):
    """What kind of turn opening a transcript entry is, or None."""
    if entry.get("type") == "system" and entry.get("subtype") == "compact_boundary":
        return "compact"
    if entry.get("type") != "user":
        return None
    content = entry["message"]["content"]
    if isinstance(content, list):
        return None if any(b.get("type") == "tool_result" for b in content if isinstance(b, dict)) else "prompt"
    if content.startswith("<command-name>/clear"):
        return "clear"
    if content.startswith(("<command-name>", "<local-command")):
        return None  # other local commands send nothing
    return "prompt"


def requests(paths, until=None):
    """One dict per API request of the main conversation, in order of time."""
    entries = []
    for path in paths:
        with open(path, encoding="utf-8") as lines:
            for i, line in enumerate(lines):
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue  # the line being written right now
                if entry.get("timestamp") and (until is None or when(entry["timestamp"]) <= until):
                    entries.append((when(entry["timestamp"]), path, i, entry))
    entries.sort(key=lambda e: e[:3])
    seen, out, pending = set(), [], None
    for t, _, _, entry in entries:
        kind = opening(entry)
        if kind:
            # a /clear or a compaction keeps its kind; the prompt after it gives the time
            kept = pending[0] if pending and pending[0] != "prompt" else kind
            pending = (kept, t)
            continue
        if entry.get("type") != "assistant" or entry.get("isSidechain"):
            continue
        usage, key = entry["message"].get("usage"), entry["message"].get("id")
        if not usage or key in seen:
            continue  # one request writes several entries with the same id
        seen.add(key)
        out.append({
            "t": t, "start": pending,
            "write": usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0),
            "read": usage.get("cache_read_input_tokens", 0),
            "output": usage.get("output_tokens", 0),
        })
        pending = None
    return out


def group(start, gap):
    if start == "compact":
        return "after a compaction"
    if start == "clear":
        return "after /clear"
    return "warm, under 5 min" if gap < 300 else "warm, 5 to 60 min" if gap < HOUR else "expired, over 1 h"


GROUPS = ["warm, under 5 min", "warm, 5 to 60 min", "expired, over 1 h", "after /clear", "after a compaction"]


def report(rows, write, read, output):
    groups = {name: [] for name in GROUPS}
    for before, r in zip([None] + rows, rows):
        r["total"] = r["write"] + r["read"]
        r["cost"] = (r["write"] * write + r["read"] * read + r["output"] * output) / 1e6
        if r["start"] and before:
            groups[group(r["start"][0], r["start"][1] - before["t"])].append(r)
    total = sum(r["cost"] for r in rows)
    lines = [f"{len(rows)} requests, US$ {total:.2f} at the prices given", "",
             f"{'first request of a turn':<24}{'n':>4}{'context':>10}{'written':>10}{'read':>10}{'US$':>9}{'all, US$':>10}"]
    for name in GROUPS:
        g = groups[name]
        if not g:
            lines.append(f"{name:<24}{0:>4}")
            continue
        mid = {k: statistics.median(r[k] for r in g) for k in ("total", "write", "read", "cost")}
        lines.append(f"{name:<24}{len(g):>4}{mid['total']:>10.0f}{mid['write']:>10.0f}{mid['read']:>10.0f}"
                     f"{mid['cost']:>9.4f}{sum(r['cost'] for r in g):>10.2f}")
    lines.append("(medians, but the last column)")
    cold = groups["expired, over 1 h"]
    if cold:
        times = statistics.median(r["cost"] / (r["total"] * read / 1e6) for r in cold)
        lines += ["", f"An expired opening cost {times:.0f} times reading the same context from a warm cache."]
    lines += ["", "Not here: the request that writes a compaction's summary (the transcript does not hold it)."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("transcripts", nargs="*")
    parser.add_argument("--until")
    parser.add_argument("--write", type=float, default=8.0)
    parser.add_argument("--read", type=float, default=0.2)
    parser.add_argument("--output", type=float, default=20.0)
    asked = parser.parse_args()
    folder = os.path.expanduser("~/.claude/projects/" + re.sub(r"[^A-Za-z0-9]", "-", os.getcwd()))
    paths = asked.transcripts or sorted(glob.glob(folder + "/*.jsonl"))
    if not paths:
        sys.exit(f"no transcripts in {folder}: run it from your project's folder, or name the files")
    rows = requests(paths, when(asked.until) if asked.until else None)
    if not rows:
        sys.exit("no API requests in these transcripts")
    print(report(rows, asked.write, asked.read, asked.output))


if __name__ == "__main__":
    main()
