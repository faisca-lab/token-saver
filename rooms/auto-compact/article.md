# A context that shrinks by itself

**Question.** Long sessions re-read everything on every request. Asking a human
to type `/clear` at each step works, and nobody wants to do it. Can the session
do it alone?

**What was tried.** The setting `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, committed in
the project's settings, on throwaway cloud sessions; and a `/clear` delivered by
a scheduled task.

**Numbers.** In the [results](results/README.md). The setting moves the
threshold as asked. A new session starts at about 78k tokens, most of it
read from the cache when sessions with the same model and settings were open
within the hour.

**What failed.** The `/clear`: it reaches the model as text, and the model has no
way to run it.

**What it means.**

- The window is a ceiling, not a target. A short task finishes below it; only a
  long one meets it. One generous number serves both.
- Does compacting re-read everything at full price? According to
  [Claude Code's documentation](https://code.claude.com/docs/en/prompt-caching),
  only when the cache has expired: "While the cache is warm, that request reads
  your prefix from the cache." After a long pause it does pay for it all.
- For a new task, a new session is cheap enough. Write down what matters first:
  a summary forgets.

**What to try next.** What a compaction at 165k loses in a real long task,
against one at 258k, with the same questions asked after each. The cost of the
summarising request itself.

## Peer review

None yet. One run per line, by the session that wrote this.
