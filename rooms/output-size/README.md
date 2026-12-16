# output-size

**Question.** How big a command output is worth filtering?

**Result (preliminary).** Claude Code already saves outputs above **~30,000 characters** to disk and shows a few KB. A 28 KB output enters whole and cost more than a 96 KB one. The 5 KB threshold often quoted is a **guess**, not a measurement.

**What it means.** Filter the middle range (roughly 5 to 30 KB) to a file and read only the failures and the last lines.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
