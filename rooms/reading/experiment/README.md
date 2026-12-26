# Experiment

- **What ran:** nine child sessions, three per condition, same prompt but for how to read: search and excerpts, the whole file, or one subagent. The file was one 131 KB C source and the question had a 9-point answer key.
- **The numbers:** [`runs.csv`](runs.csv), one line per session, copied from the
  usage the API reported (Claude Code, claude-opus-5-5, December 2026).
- **Summarise it:** `python3 tools/summarise.py rooms/reading/experiment/runs.csv`
  from the repository's root (standard library only). It also fits the price
  of each kind of token to the costs.
- **Not here:** the original prompts and files, which belong to a private game
  project. To replicate, use a file and a question of your own and write the
  answer key first.
