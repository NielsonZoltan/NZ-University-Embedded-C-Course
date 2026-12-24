---
tags: [concept, c-library, group-library]
status: seed
---
# Freestanding vs Hosted

## The idea
A hosted implementation has the full library and an OS; a freestanding one (typical firmware) guarantees only a few headers like stdint.h.

## Why it matters
Firmware usually runs with no OS, so only some of the standard library is guaranteed. Knowing which headers are always there (`stdint.h`, `stddef.h`, `stdbool.h`, `limits.h`, `stdarg.h`, `float.h`) tells you what code can move between targets with no porting.

## In our designs
- Our STM32 projects are compiled as hosted C but run bare metal: newlib supplies `printf`, `malloc` and the rest, and the board code supplies the missing OS pieces through [[Syscalls]].
- Startup code calls `main()` directly; there is no shell to return to, so `main` never returns.

## Related
- [[C Standard Library]]
- [[C Standard Library - Index]]

## Check yourself
- List four headers a freestanding implementation must provide.
- Who provides `_write` when a bare-metal program calls `printf`?

## My notes


## Sources
- Freestanding headers: ISO/IEC 9899:2011 (C11) clause 4 paragraph 6; program startup in a freestanding environment: 5.1.2.1.
