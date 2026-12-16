# base-and-helpers

**Question.** What does a session cost before any work, and what do helper sessions cost?

**Result (preliminary).** A new session starts at **78 to 84k tokens**; turning off unused connectors removes about **13%** of that (~11k). A child session for an experiment cost **US$ 0.02 on Haiku** against **~US$ 1 on Opus**.

**What it means.** No subagents or child sessions by habit; when one is needed, a small model. Trimming connectors helps a little.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
