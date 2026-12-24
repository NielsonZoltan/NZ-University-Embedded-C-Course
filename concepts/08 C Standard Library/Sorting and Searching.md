---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Sorting and Searching

## The idea
qsort and bsearch work on any array using a comparison function.

## Why it matters
`qsort` sorts any array and `bsearch` finds a key in a sorted one; you supply a comparison function that returns negative, zero or positive. It's generic code reused instead of rewritten, at the cost of a function call per comparison.

## In our designs
- Use them for small configuration tables (look up a command name in a sorted table). Avoid `qsort` in hard real-time paths: its run time depends on the data, and newlib's version recurses, so it uses stack.
- A comparator written as `return a - b;` can overflow for large ints; compare with `(a > b) - (a < b)`.

## Related
- [[qsort()]]
- [[Function Pointer]]
- [[C Standard Library - Index]]

## Check yourself
- Write a comparator for `uint32_t` values that can't overflow.
- Why must the array be sorted before `bsearch`, and sorted with the same comparator?

## My notes


## Sources
- `bsearch`: ISO/IEC 9899:2011 (C11) 7.22.5.1; `qsort`: 7.22.5.2.
