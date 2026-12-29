---
tags: [concept, c-library, group-headers]
status: seed
---
# stddef.h

## The idea
size_t, ptrdiff_t, NULL and offsetof.

## Why it matters
`<stddef.h>` holds the types the language itself needs: `size_t` (result of `sizeof`), `ptrdiff_t` (pointer difference), `NULL`, `offsetof`, and `max_align_t`. It's a freestanding header, so it is always available.

## In our designs
- Use `size_t` for buffer lengths and indexes, and print it with `%zu`.
- On the STM32 `size_t` is 32 bits (`unsigned int`); don't store one in a `uint16_t`.

## Related
- [[size_t]]
- [[offsetof]]
- [[C Standard Library - Index]]

## Check yourself
- Which type does `sizeof` give, and how do you print it?
- Is `<stddef.h>` available in a freestanding build?

## My notes


## Sources
- `<stddef.h>`: ISO/IEC 9899:2011 (C11) 7.19; freestanding headers: clause 4 paragraph 6.
