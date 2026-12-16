# cache-expiry

**Question.** What does it cost to come back to a conversation after a long pause?

**Result (preliminary).** A resume after the prompt cache expires (more than 1 hour idle) costs **32 to 34 times** the same turn with a warm cache: about **US$ 2** for the first message of a long Opus session. Right after `/clear`, about US$ 0.20; warm, about US$ 0.05.

**What it means.** Close the task and `/clear` before any pause of more than an hour. The biggest avoidable cost found.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).
