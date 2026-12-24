---
tags: [concept, c-library, group-headers]
status: seed
---
# stdbool.h

## The idea
bool, true and false (built in from C23).

## Why it matters
`<stdbool.h>` gives `bool`, `true` and `false` (`bool` is `_Bool`). Converting any non-zero value to `bool` gives 1, unlike assigning to a `uint8_t` flag where 256 becomes 0.

## In our designs
- Module 2 uses `stdbool.h` for flags; prefer it over `#define TRUE 1` for new code.
- In C23 `bool`, `true` and `false` are keywords and the header is no longer needed; CubeIDE's GCC defaults to an earlier standard, so keep the include.

## Related
- [[bool (C)]]
- [[C Standard Library - Index]]

## Check yourself
- What is `(bool)256`? What is `(uint8_t)256`?
- Why is `if (flag == true)` riskier than `if (flag)` when `flag` is an `int`?

## My notes


## Sources
- `<stdbool.h>`: ISO/IEC 9899:2011 (C11) 7.18; conversion to `_Bool`: 6.3.1.2.
- Keywords in C23: ISO/IEC 9899:2024 6.4.1.
