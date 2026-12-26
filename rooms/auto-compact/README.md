# auto-compact

**Question.** Can a session keep its context small by itself, so nobody has to type `/clear`?

**Result (preliminary).** Yes, with one setting. `CLAUDE_CODE_AUTO_COMPACT_WINDOW` in the project's `.claude/settings.json` moved the automatic compaction from 367,000 tokens to **165,600** (window 200000) or **257,600** (window 300000). A session cannot run `/clear` on itself.

**What it means.** The window is a ceiling: a short task ends before it and pays nothing for it, so set it for your longest useful task and start a new session for a new one.

See the [article](article.md), the [results](results/README.md) and [how to repeat it](experiment/README.md).
