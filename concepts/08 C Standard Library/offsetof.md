---
tags: [concept, c-library, group-headers]
status: seed
---
# offsetof

## The idea
A macro giving a member's byte offset inside a struct.

## Why it matters
`offsetof(type, member)` gives the byte offset of a member, including any padding before it. It lets you check a struct matches a register map or a wire format, and is how `container_of`-style code finds the parent struct.

## In our designs
- Module 2 prints `offsetof(Padded, value)=4`: three padding bytes after a `uint8_t flag`.
- Pair it with `_Static_assert(offsetof(Regs, CR2) == 0x04, "layout")` so a layout mistake fails the build.

## Related
- [[Struct Padding]]
- [[C Standard Library - Index]]

## Check yourself
- For `struct { uint8_t a; uint32_t b; }`, what is `offsetof(b)` on the STM32, and why?
- How would you check at compile time that a struct matches a datasheet's register offsets?

## My notes


## Sources
- `offsetof`: ISO/IEC 9899:2011 (C11) 7.19 paragraph 3; `_Static_assert`: 6.7.10.
- Module 2 (`02_c_in_depth`) struct padding example.
