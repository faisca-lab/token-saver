# Experiment

1. In a repository, commit `.claude/settings.json` with:

   ```json
   { "env": { "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "200000" } }
   ```

2. Open a Claude Code cloud session on that commit with a one-line prompt:
   `Run only: echo "window=$CLAUDE_CODE_AUTO_COMPACT_WINDOW"`.
3. Read the session's details (the `get_session` tool of the cloud's own MCP
   server): `autocompact_state` gives `source`, `effective_window` and
   `threshold`; `usage` and the first request give the base and its cache.
4. For `/clear`: from another session, make a scheduled task whose prompt is
   `/clear`, aimed at the first, and fire it.

- **Needs:** Claude Code in the cloud (2.1.358 here). About US$ 0.15 in all.
- `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` was 92 in our environment. The numbers fit
  (window - 20,000) x 0.92; without it the threshold may differ.
