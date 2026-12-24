---
tags: [concept, c-library, group-formatted-i-o]
status: seed
---
# Format String Bug

## The idea
Passing user data as a format string (printf(s)) can crash or leak data.

## Why it matters
`printf(s)` treats the contents of `s` as a format. If `s` came from outside (a UART command, a network packet) and holds `%x` or `%s`, printf reads arguments that were never passed: it leaks stack memory or crashes. `%n` even writes to memory.

## In our designs
- Always write `printf("%s", s)` or `HAL_UART_Transmit(&huart2, (uint8_t *)s, strlen(s), ...)` when echoing received text.
- GCC's `-Wformat-security` (enabled with `-Wformat`) warns about a non-literal format with no arguments.

## Related
- [[Security]]
- [[C Standard Library - Index]]

## Check yourself
- What could `printf(rx_buf)` print if a user sends `%x %x %x %x`?
- Rewrite `snprintf(out, sizeof out, name)` safely.

## My notes


## Sources
- Behaviour when arguments are missing is undefined: ISO/IEC 9899:2011 (C11) 7.21.6.1 paragraph 2.
- `-Wformat-security`: GCC manual, Warning Options.
