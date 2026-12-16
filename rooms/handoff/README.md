# handoff

**Question.** How should one conversation hand its work to the next?

**Result (preliminary).** A real ~200k-token session, five handoffs, 20 questions: no handoff 15/20 (all results are in the repository; what is lost is the process); pointers only 17 to 17.5 (~2.5k tokens); free summary 18 and fixed template 18 (~10k); Claude Code's own compaction **20/20** (~8.5k), thanks to its sections on errors fixed and every user message.

**What it means.** A handoff carries what is in progress and where, the errors fixed and the user's requests with their state; it does not repeat results.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
