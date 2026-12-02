---
tags: [concept, c-memory, group-storage]
status: seed
---
# static

## The idea
On a local: keeps its value between calls. At file scope: makes the name private to the file.

One keyword, two unrelated jobs:

```c
// 1. static local: lives for the whole program, initialised once
void update_state(void) {
    static int counter = 0;    // not reset on each call
    counter++;
}

// 2. static at file scope: internal linkage, invisible to other .c files
static uint8_t rx_buf[64];     // only this file can touch it
static void helper(void) { }   // only this file can call it
```

A static local is stored like a global (in [[Data Section (.data)|.data]] or
[[BSS Section (.bss)|.bss]], not on the [[Stack]]) but only visible inside its function. Its
initialiser runs once, before `main`, not on the first call.

## Why it matters
- File-scope `static` is C's way of making a module's internals private. A driver's state and
  helpers should be `static`; only the functions in its `.h` should be visible. This avoids name
  clashes between modules and stops other code poking at internal state.
- Static locals keep state without globals, but a function with a static local is not reentrant:
  calling it from both main and an ISR shares one copy.

## In our designs
- Module 1 exercise 2 is the static local counter.
- Module 2 exercise 1 (multi-file `led.c`) uses file-scope `static` for private module data.
- In CubeMX-generated code, the HAL handles (`huart2`, `htim2`) are *not* static because the
  interrupt file (`stm32l4xx_it.c`) uses them via `extern`.

## Related
- [[Static Storage]]
- [[Internal Linkage]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- What does Module 1's `update_state()` print on its third call, and why?
- Two `.c` files both define `int count;` at file scope. What happens at link time? What if both are `static`?
- Where in memory does a static local live?

## My notes


## Sources
- Storage-class specifiers: ISO/IEC 9899:2011 (C11) 6.7.1; linkage: 6.2.2 paragraph 3; static storage duration and initialisation before startup: 6.2.4 paragraph 3.
- Module 1 exercise 2: [01_c_fundamentals/README.md](../../01_c_fundamentals/README.md)
