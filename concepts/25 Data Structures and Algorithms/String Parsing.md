---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# String Parsing

## The idea
Splitting and converting text, e.g. commands from a UART, safely with bounds checks.

## Why it matters
Text from a UART or network is untrusted. Parsing it safely means bounding every copy, rejecting overlong lines, checking every number conversion, and never assuming the terminator is there.

## In our designs
- Collect a line into a fixed buffer from a ring buffer, stop at `\n` or when full (then discard to the next newline), tokenise in place, convert numbers with `strtol` and check `end` and `errno`.
- Test the parser on a PC with bad input: empty lines, overlong lines, `0x` with no digits, negative numbers.

## Related
- [[Command Line Interface]]
- [[strtol()]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What should a line reader do when the line is longer than its buffer?
- List three inputs a command parser must reject.

## My notes


## Sources
- `strtol` error reporting: ISO/IEC 9899:2011 7.22.1.4.
- CERT C Coding Standard, STR31-C (guarantee storage for strings has sufficient space).
