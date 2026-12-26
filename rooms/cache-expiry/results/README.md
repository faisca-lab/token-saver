# Results

Medians of the first request of a turn. Prices: US$ 8 per million tokens
written to the cache, 0.20 read, 20 output, which fit what the API reported for
claude-opus-5-5 (one-hour cache). Claude Code in the cloud.

## A scientist's session, 11 to 14 December 2026 (501 requests, US$ 44.36)

| Before the turn | n | Context | Written | US$ |
|---|---:|---:|---:|---:|
| pause under 5 min | 28 | 224,883 | 318 | 0.0523 |
| pause of 5 to 60 min | 8 | 245,878 | 347 | 0.0600 |
| pause over 1 h (expired) | 3 | 332,948 | 278,866 | 2.2615 |
| `/clear` (both after an expired cache) | 2 | 77,056 | 23,026 | 0.1974 |
| compaction | 2 | 83,172 | 29,122 | 0.2488 |

The three expired openings alone were 14% of the whole session.

## A coordinating session, up to 26 December 2026 (1,639 requests)

One long conversation that reviews and merges the work of others, so it is
woken often. Same script and the same prices, although other models may have
served part of it: read the US$ as a scale, not a bill.

| Before the turn | n | Context | Written | US$ |
|---|---:|---:|---:|---:|
| pause under 5 min | 293 | 263,917 | 322 | 0.0659 |
| pause of 5 to 60 min | 176 | 228,460 | 443 | 0.0643 |
| pause over 1 h (expired) | 38 | 236,344 | 175,151 | 1.4335 |
| compaction | 14 | 125,284 | 64,904 | 0.5398 |

The 38 expired openings were US$ 53.62 of US$ 182.91: **29% of the session**.
Not reviewed by a peer yet.

**Not measured:** the request that writes a compaction's summary (the
transcript does not hold it).
