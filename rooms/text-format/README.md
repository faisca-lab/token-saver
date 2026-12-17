# text-format

**Question.** Does the form of the text (English, JSON, abbreviations) save tokens?

**Result (preliminary).** Changing the form changes the cost by **at most 14%**. Abbreviating by script damaged data **without the quality score dropping**, which makes it dangerous.

**What it means.** Habits save far more than formats. Do not compress text by script.

**Where it came from.** Measured in December 2026 on real Claude Code
sessions (Claude Opus) of a game project, by the scientists Iara and
Tomé. The scripts live in the project's private lab; they will be
republished here without the project's data. Peer review is in
progress: numbers may move, the conclusions do not rest on one number.

**Open:** replicate on GPT (Codex) and on small models (Haiku, Luna).

## GPT replication

On one synthetic handoff, GPT-4o JSON used 68.9% more tokens than English prose.
The earlier 14% bound did not hold here; a literal check found no missing facts.
See the [article](article.md) for methods, limitations and Qwen results.
