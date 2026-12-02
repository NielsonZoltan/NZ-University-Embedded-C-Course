---
tags: [concept, c-memory, group-arrays-and-strings]
status: seed
---
# C String

## The idea
A char array ending in a '\0' byte.

```c
char name[] = "motor";   // 6 bytes: 'm','o','t','o','r','\0'
sizeof(name);            // 6: counts the terminator
strlen(name);            // 5: counts up to, not including, '\0'
```

There's no length stored anywhere. Every string function walks the bytes until it finds the
zero. So a string always needs **one more byte than its length**, and a missing `'\0'` means
functions run off the end into whatever memory follows.

Safe habits:
- Use `snprintf(buf, sizeof buf, ...)`, which always terminates and never writes past `sizeof buf`.
- Avoid `strcpy`, `strcat`, `sprintf` and `gets`; they don't know the buffer size.
- `strncpy` does *not* always terminate. Know that before using it.
- A string literal (`"abc"`) lives in flash on the STM32 and must not be modified; point to it
  with `const char *`.

## Why it matters
Buffer overflows from strings are the classic C bug: they corrupt neighbouring variables or the
[[Stack]] and the crash appears somewhere else entirely. On an MCU with no memory protection
nothing stops the overwrite.

## In our designs
- Module 3 sends text over UART: `HAL_UART_Transmit(&huart2, (uint8_t *)msg, strlen(msg), 100)`.
  Use `strlen`, not `sizeof`, if the buffer is bigger than the text.
- Module 2 exercise 3: `snprintf` cut `"temp=12"` short safely, and a 16-byte line buffer holds 15
  characters plus `'\0'`.
- Received UART bytes aren't a string until *you* add the `'\0'`.

## Related
- [[Null Terminator]]
- [[String Literal]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- How many bytes does `char s[] = "ADC=4095";` take?
- Why is `sprintf(buf, "%d", x)` risky and `snprintf(buf, sizeof buf, "%d", x)` not?
- You received 5 bytes over UART into `rx[8]`. What must you do before calling `strcmp` on it?

## My notes


## Sources
- Definition of a string: ISO/IEC 9899:2011 (C11) 7.1.1; `snprintf`: C11 7.21.6.5; modifying a string literal is undefined: C11 6.4.5 paragraph 7.
- Module 2 exercise 3: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
