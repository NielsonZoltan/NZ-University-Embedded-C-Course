---
tags: [concept, c-library, group-formatted-i-o]
status: seed
---
# printf Format Specifiers

## The idea
%d signed, %u unsigned, %x hex, %c char, %s string, %p pointer, %f float, %% a percent sign.

A specifier is `%[flags][width][.precision][length]conversion`:

| Example | Prints | Notes |
|---|---|---|
| `%d` / `%i` | `-42` | `int` |
| `%u` | `42` | `unsigned int` |
| `%5d` | `   42` | width 5, right aligned |
| `%-5d|` | `42   |` | `-` = left align |
| `%05d` | `00042` | `0` = zero pad |
| `%x` / `%X` | `ff` / `FF` | hex, no `0x` |
| `%#x` | `0xff` | `#` adds the prefix |
| `0x%08lX` | `0x2000ABCD` | `l` = long |
| `%c` | `A` | one char |
| `%s` / `%.4s` | `hello` / `hell` | string / at most 4 chars |
| `%p` | `0x20000100` | pointer (cast to `void *`) |
| `%.2f` | `3.14` | double (floats are promoted) |
| `%%` | `%` | |

The specifier must match the argument's type after promotion. For fixed-width types, either cast
or use `<inttypes.h>`:

```c
uint32_t t = HAL_GetTick();
printf("t=%lu\n", (unsigned long)t);     // portable by cast
printf("t=%" PRIu32 "\n", t);           // portable by macro
printf("n=%zu\n", sizeof(buf));          // size_t
```

## Why it matters
A mismatched specifier is [[Undefined Behaviour]]: `printf("%d", some_uint64)` reads the wrong
number of bytes and can garble every argument after it. GCC checks format strings against
argument types with `-Wformat` (in `-Wall`); read those warnings.

## In our designs
- On the STM32 (ARM, 32-bit), `uint32_t` is `unsigned long`, so `%u` on it triggers a GCC
  warning even though both are 32 bits; on your PC it may be `unsigned int`. That's why the
  course code casts to `(unsigned long)` with `%lu`, or uses `PRIu32`.
- Module 1 prints a register value with `0x%02X`.
- `%f` needs float support in newlib-nano (see [[newlib]]).

## Related
- [[printf()]]
- [[C Standard Library - Index]]

## Check yourself
- Print a `uint8_t` register value as `0x0A` (two hex digits, uppercase, with prefix).
- Why is `printf("%d", sizeof(x))` wrong, and what should it be?
- What does `printf("%5.1f|", 3.14159)` print?

## My notes


## Sources
- `fprintf` conversion specifications: ISO/IEC 9899:2011 (C11) 7.21.6.1; mismatch is undefined (paragraph 9).
- `PRIu32` and friends: C11 7.8.1.
- `uint32_t` as `unsigned long` on arm-none-eabi: newlib `_default_types.h` (general practice, not checked against the file for this toolchain version).
