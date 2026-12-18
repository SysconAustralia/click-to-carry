# Token log (our results)

Tokens per step = what the chat re-reads on every step. Measured with the Claude desktop app's `get_usage`, 18 Dec 2026.

| Move | Before (per step) | After (per step) | Note size | Saved |
|---|---|---|---|---|
| Carry-forward: tools site and connector chat | 320,472 | 118,166 | ~1,300 | 63% |
| Carry-forward: video production chat | 295,874 | 119,191 | ~1,100 | 60% |
| Carry-forward: website traffic chat | 227,916 | 128,304 | ~1,300 | 44% (measured after reading three files; ~9k higher) |
| Carry-forward: book publishing chat | 300,728 | 116,937 | ~1,300 | 61% (measured first; low figure) |
| Carry-forward in a chain: Carry on 1 → 2 (building this skill) | ~275,000 | 116,632 | ~1,300 | 58% (measured first) |
| Carry-forward: image-heavy analysis chat | 438,514 | 110,634 | ~1,500 | 75% (largest saving; lowest after figure) |
| Design job in a fresh agent + design skill, vs the long chat | ~240k–320k | ~125k for the whole job | skill ~650 | about half or more |

About 75k of each "after" figure is the app's own fixed setup (tools, connectors, skills), not the note. The same design job run with and without the design skill used about the same tokens (0–3% fewer) but finished 27–36% faster, in one round fewer.

This file is fixed. Copy the table to `TOKENS_LOG.md` in your notes folder and add your own lines there; the optimizer reads that copy.
