# reading

**Question.** Is it cheaper to read a large file whole, by search and excerpts, or through a subagent?

**Result (preliminary).** Same question about one 131 KB source file, three runs each way, 9-point answer key: grep and excerpts **US$ 0.80**, 17 s; whole file **US$ 1.24 (+55%)**, 20 s, and +56k tokens left in context; subagent **US$ 1.01 (+25%)**, 45 s (×2.6). All 27 of 27 correct. Spread between runs ~US$ 0.01.

**What it means.** Search and read excerpts; never a large file whole. A subagent does not pay off for a question inside one file (a question that opens many files is not measured yet).

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
