# Experiment

- **What ran:** twelve child sessions, three per condition, on a command that prints a table: sent to a file, printed whole (96 KB), only failures and the tail, and a shorter version printed whole (28 KB, with 3 questions instead of 9).
- **The numbers:** [`runs.csv`](runs.csv), one line per session, copied from the
  usage the API reported (Claude Code, claude-opus-5-5, December 2026).
- **Summarise it:** `python3 tools/summarise.py rooms/output-size/experiment/runs.csv`
  from the repository's root (standard library only). It also fits the price
  of each kind of token to the costs.
- **Not here:** the original prompts and files, which belong to a private game
  project. To replicate, use a file and a question of your own and write the
  answer key first.
