---
tags: [concept, c-memory, group-arrays-and-strings]
status: seed
---
# Array Decay

## The idea
An array used in an expression becomes a pointer to its first element, so sizeof inside a function gives the pointer size.

```c
void fill(uint8_t buf[], size_t len);   // buf is really uint8_t *

uint8_t data[16];
sizeof(data);            // 16: here data is still an array
fill(data, sizeof data); // data decays to &data[0]

void fill(uint8_t buf[], size_t len) {
    sizeof(buf);         // 4 on the STM32, 8 on a 64-bit PC: it's a pointer now
}
```

The exceptions, where an array does *not* decay: `sizeof arr`, `&arr` (pointer to the whole
array), and a string literal initialising a char array.

## Why it matters
- A function can never find out how long an array is from the array alone. **Always pass the
  length** (or use a terminator, like a [[C String]]'s `'\0'`).
- `sizeof(buf)/sizeof(buf[0])` inside a function silently gives the wrong count. GCC warns about
  `sizeof` on an array parameter (`-Wsizeof-array-argument`).
- You can't assign or return an array by value; wrap it in a struct if you need to copy it.

## In our designs
- HAL follows the rule: `HAL_UART_Transmit(&huart2, buf, len, timeout)` takes a pointer and a
  length.
- Module 2 exercise 3: "inside function: sizeof(buf) = 8 ... it's 4 on the STM32".
- A handy macro for real arrays only: `#define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))`.

## Related
- [[Array]]
- [[sizeof]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- What does `sizeof` give for a `uint32_t arr[10]` in the function where it's declared, and inside a function it's passed to?
- Why does `ARRAY_LEN` give the wrong answer on a parameter?
- Name the three places where an array doesn't decay.

## My notes


## Sources
- Array-to-pointer conversion and its exceptions: ISO/IEC 9899:2011 (C11) 6.3.2.1 paragraph 3.
- Array parameters adjusted to pointers: C11 6.7.6.3 paragraph 7.
- Module 2 exercise 3: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
