---
tags: [concept, c-library, group-library]
status: seed
---
# errno

## The idea
A global error code set by some library functions.

## Why it matters
Some library functions report failure by setting `errno`. It's never cleared by the library, and may be set even on success, so the only reliable pattern is: set `errno = 0`, call, then check the return value and `errno` together.

## In our designs
- `strtol` is the main case in our code: see [[String to Number Conversion]].
- In newlib `errno` is per-reentrancy-structure (a macro, not a plain global), so it works per task under an RTOS that sets that up.

## Related
- [[errno.h]]
- [[C Standard Library - Index]]

## Check yourself
- Why set `errno = 0` before calling `strtol`?
- Can a successful library call change `errno`?

## My notes


## Sources
- `errno` is zero at startup, never set to zero by the library, and may be set nonzero on success: ISO/IEC 9899:2011 (C11) 7.5 paragraph 3.
