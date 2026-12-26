# Experiment

- **Run it on your own sessions:** `python3 measure.py`, from your project's
  folder (or name the transcripts). `--write`, `--read` and `--output` take
  your model's prices.
- **Needs:** Python 3.11 or newer, and the transcripts Claude Code keeps in
  `~/.claude/projects/`. No key, no network: nothing leaves your machine.
- **What it does:** takes every API request of the main conversation, finds
  the first one of each turn, and groups it by what came before: a short
  pause, one longer than the cache's hour, a `/clear`, a compaction.
- **Our transcripts are not here:** they hold whole private conversations.
  Only the numbers are, in [the results](../results/README.md).
