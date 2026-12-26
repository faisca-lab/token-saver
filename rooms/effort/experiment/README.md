# Experiment

- **What ran:** six child sessions, three per effort level, on one small checking task with 5 points.
- **The numbers:** [`runs.csv`](runs.csv), one line per session, copied from the
  usage the API reported (Claude Code, claude-opus-5-5, December 2026).
- **Summarise it:** `python3 tools/summarise.py rooms/effort/experiment/runs.csv`
  from the repository's root (standard library only). It also fits the price
  of each kind of token to the costs.
- **Not here:** the original prompts and files, which belong to a private game
  project. To replicate, use a file and a question of your own and write the
  answer key first.
