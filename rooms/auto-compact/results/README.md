# Results

26 December 2026, Claude Code 2.1.358 in the cloud, one session per line.

| Window set | Model | Effective window | Compacts at | Source reported |
|---|---|---:|---:|---|
| none | Sonnet 5.6 | 380,000 | 367,000 | experiment |
| 200000 | Sonnet 5.6 | 180,000 | 165,600 | env |
| 200000 | Haiku 5.5 | 180,000 | 165,600 | env |
| 300000 | Haiku 5.5 | 280,000 | 257,600 | env |

| A new session's first request | Tokens | From the cache |
|---|---:|---:|
| Sonnet 5.6, others like it open within the hour | 78,197 | 55,873 (71%) |
| Haiku 5.5, no other known to be open | 78,231 | 0 |

A `/clear` sent by a scheduled task arrived as ordinary text and cleared
nothing (one try).
