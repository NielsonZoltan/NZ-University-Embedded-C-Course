---
tags: [concept, algorithms, group-structures]
status: seed
---
# Lookup Array

## The idea
An array indexed directly by a key, e.g. a command number.

## Why it matters
An array indexed by the key gives O(1) lookups with no search: command byte to handler, ADC code to temperature, segment pattern for a digit. It trades memory (one entry per possible key) for speed and simplicity.

## In our designs
- A dispatch table `handler_t handlers[CMD_COUNT]` replaces a long `switch`; always range-check the index before using it, because a bad byte from the UART is an out-of-bounds read.
- Large constant tables go in flash with `const`.

## Related
- [[Dispatch Table]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What check must come before `handlers[cmd]()`?
- Where does `const uint16_t table[256]` live on the STM32?

## My notes


## Sources
- General practice; `const` objects placed in `.rodata` (flash) by the GNU linker script: GNU `ld` manual, SECTIONS.
