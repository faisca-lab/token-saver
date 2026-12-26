# token-saver

> How much does an AI coding session really spend, and what actually saves it?

Part of [faisca-lab](https://github.com/faisca-lab). Measured, reviewed,
reproducible. First results from Claude Code (Claude Opus), December 2026;
peer review in progress.

## The short answer

Almost everything you can save comes from **habits**, not from the form of
the text:

1. **Close the task and `/clear` before a pause of more than an hour.** A
   cold resume costs 32 to 34 times a warm one (~US$ 2 on a long session).
2. **Search and read excerpts, never a large file whole** (+55% whole,
   +25% through a subagent).
3. **What stays in context is what costs:** each token is re-read about 60
   times until `/clear`.
4. **Filter medium command outputs** (about 5 to 30 KB) to a file; above
   ~30k characters the tool already does it.
5. **Let long sessions compact by themselves:** one setting moves the ceiling
   (from 367k tokens to 166k or 258k in our tests).
6. **Rewording, JSON or abbreviations save at most 14%**, and abbreviating
   by script silently damages data.

## Rooms

| Room | Question | What it means |
|---|---|---|
| [cache-expiry](rooms/cache-expiry/) | What does it cost to come back to a conversation after a long pause? | Close the task and `/clear` before any pause of more than an hour. The biggest avoidable cost found. |
| [auto-compact](rooms/auto-compact/) | Can a session keep its context small by itself, so nobody has to type `/clear`? | Yes, with one setting. It is a ceiling: set it for your longest useful task, and open a new session for a new one. |
| [reading](rooms/reading/) | Is it cheaper to read a large file whole, by search and excerpts, or through a subagent? | Search and read excerpts; never a large file whole. A subagent does not pay off for a question inside one file (a question that opens many files is not measured yet). |
| [what-fills-context](rooms/what-fills-context/) | What fills an AI coding session's context? | What weighs is how long things stay in context, not rewriting. Editing instead of rewriting is still right, but saves little. |
| [output-size](rooms/output-size/) | How big a command output is worth filtering? | Filter the middle range (roughly 5 to 30 KB) to a file and read only the failures and the last lines. |
| [effort](rooms/effort/) | Does high reasoning effort pay off over medium on small tasks? | Medium for routine work. Change effort right after a `/clear`, not mid-conversation. |
| [text-format](rooms/text-format/) | Does the form of the text (English, JSON, abbreviations) save tokens? | Habits save far more than formats. Do not compress text by script. On GPT-4o (one synthetic handoff), JSON cost 69% more than English prose: prefer plain prose. |
| [handoff](rooms/handoff/) | How should one conversation hand its work to the next? | A handoff carries what is in progress and where, the errors fixed and the user's requests with their state; it does not repeat results. |
| [base-and-helpers](rooms/base-and-helpers/) | What does a session cost before any work, and what do helper sessions cost? | No subagents or child sessions by habit; when one is needed, a small model. Trimming connectors helps a little. |

## Team

Cards in [`team/`](team/). Lead: Zero. Scientists: Iara and Tomé (Claude).
Coordinator: Claude.
Replication: Codex (GPT).

## Licence

Code: MIT (`LICENSE`). Text and data: CC BY 4.0 (`LICENSE-TEXT.md`).

Português: [README.pt-BR.md](README.pt-BR.md).
