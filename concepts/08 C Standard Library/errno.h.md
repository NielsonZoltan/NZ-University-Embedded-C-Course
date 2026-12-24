---
tags: [concept, c-library, group-headers]
status: seed
---
# errno.h

## The idea
errno and error codes like EINVAL.

## Why it matters
`<errno.h>` declares `errno` and the error codes the library uses: the standard guarantees only `EDOM`, `ERANGE` and `EILSEQ`; POSIX and newlib add many more (`EINVAL`, `ENOMEM`...).

## In our designs
- Our own drivers return status codes (like HAL's `HAL_OK`/`HAL_ERROR`) instead of using `errno`; reserve `errno` for checking library calls such as `strtol`.
- Some projects reuse the newlib codes (`-EINVAL`) as return values so the names are familiar.

## Related
- [[errno]]
- [[C Standard Library - Index]]

## Check yourself
- Which three `errno` macros does C11 require?
- Why do drivers usually return an error code rather than set `errno`?

## My notes


## Sources
- `<errno.h>` contents: ISO/IEC 9899:2011 (C11) 7.5 paragraph 2.
