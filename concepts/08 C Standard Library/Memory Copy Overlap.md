---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Memory Copy Overlap

## The idea
memcpy requires non-overlapping areas; use memmove if they may overlap.

## Why it matters
`memcpy` assumes the source and destination don't overlap and may copy in any order or width; with overlap the result is undefined and often corrupted. `memmove` handles overlap as if through a temporary buffer.

## In our designs
- Shifting bytes inside one buffer (dropping a parsed command from the front of a UART receive buffer) is the classic overlap case: use `memmove(buf, buf + n, len - n)`.
- A DMA buffer and a CPU copy touching the same memory is a different problem (concurrency), not fixed by `memmove`.

## Related
- [[memcpy()]]
- [[memmove()]]
- [[C Standard Library - Index]]

## Check yourself
- Is `memcpy(buf, buf + 1, 9)` defined? What should it be?
- Why might an optimised `memcpy` break on overlap when a simple byte loop seems to work?

## My notes


## Sources
- `memcpy`: ISO/IEC 9899:2011 (C11) 7.24.2.1 (overlap undefined, paragraph 2); `memmove`: 7.24.2.2.
