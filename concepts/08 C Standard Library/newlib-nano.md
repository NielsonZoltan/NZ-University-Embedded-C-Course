---
tags: [concept, c-library, group-library]
status: seed
---
# newlib-nano

## The idea
A smaller newlib build (--specs=nano.specs) with a lighter printf and malloc.

## Why it matters
newlib-nano is a size-optimised build of newlib. Its `printf` and `malloc` are much smaller, which matters on a part with 128 KB of flash like the L412, at the cost of features: no float formatting by default and a simpler allocator.

## In our designs
- CubeIDE uses it by default (*Runtime library: Reduced C (--specs=nano.specs)*).
- To print floats, see [[Float printf on newlib-nano]].

## Related
- [[newlib]]
- [[C Standard Library - Index]]

## Check yourself
- Which linker option selects newlib-nano?
- Name one feature newlib-nano leaves out by default.

## My notes


## Sources
- `--specs=nano.specs`: GNU Arm Embedded Toolchain `readme.txt`, newlib-nano section (general practice).
- STM32L412KB flash size 128 KB: ST STM32L412xx datasheet, device overview.
