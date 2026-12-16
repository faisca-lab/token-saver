# what-fills-context

**Question.** What fills an AI coding session's context?

**Result (preliminary).** Two real sessions: what the session itself writes is **47 to 50%** of what enters (file writes, thinking, text); tool results about 50% (reading files ~20%); the human's messages **0.1%**. Each token is re-read **~60 times** until `/clear`. Rewrites of existing files were only **3.7%** of file writing: the rest were new files.

**What it means.** What weighs is how long things stay in context, not rewriting. Editing instead of rewriting is still right, but saves little.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
