---
tags: [reference, ld-option]
status: stub
gen: c11f0da1e7bc
---
# ld --stub-group-size

**Maximum size of a group of input sections that can be handled by one stub section. A negative value locates all stubs after their branches (with a group size of -N), while a positive value allows two groups of input sections, one before, and one after each stub section. Values of +/-1 indicate the linker should choose suitable defaults.**

```
--stub-group-size=N
```

Through gcc, pass it as `-Wl,--stub-group-size`.

## Related
- [[Linker Options Index]]
- [[Linker]]

## My notes


## Sources
- `arm-none-eabi-ld --help` output (GNU Binutils, GNU Tools for STM32); GNU ld manual
