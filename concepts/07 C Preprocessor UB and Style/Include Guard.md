---
tags: [concept, c-advanced, group-preprocessor]
status: seed
---
# Include Guard

## The idea
#ifndef X_H / #define X_H / #endif around a header so including it twice is harmless.

```c
// led.h
#ifndef LED_H
#define LED_H

#include <stdint.h>

void led_init(uint8_t pin);
void led_toggle(void);

#endif /* LED_H */
```

The first time `led.h` is included, `LED_H` isn't defined, so the contents go in and `LED_H`
gets defined. The second time (in the same `.c` file), `#ifndef LED_H` is false and the whole
header is skipped.

`#pragma once` does the same in one line. It isn't in the C standard, but GCC, Clang and the ARM
compilers all support it. Pick one style per project.

## Why it matters
`#include` just pastes the file in. Headers include other headers, so the same header easily
arrives twice in one `.c` file. Function prototypes can repeat harmlessly, but a repeated
`typedef` (before C11), `struct` or `enum` definition is a compile error. Guards make every header
safe to include in any order, any number of times.

Note: guards work per `.c` file. They don't stop the same header being read once for each `.c`
file, which is why headers hold **declarations**, not definitions (`extern int x;`, never
`int x = 0;`).

## In our designs
- Module 2 exercise 1: "add a second `#include "led.h"` → still compiles. Why? (look at led.h)".
- CubeMX-generated headers use `#ifndef __MAIN_H` style guards. Names starting with `__` or `_`
  plus a capital are reserved for the implementation, so in your own headers use `LED_H` style.

## Related
- [[Header File]]
- [[pragma once]]
- [[C Preprocessor UB and Style - Index]]

## Check yourself
- What error do you get if a header defining a struct is included twice with no guard?
- Do include guards stop "multiple definition" *linker* errors from `int x = 0;` in a header? Why not?
- Why is `__LED_H` a poor guard name?

## My notes


## Sources
- `#include`, `#ifndef`, `#define`: ISO/IEC 9899:2011 (C11) 6.10.2, 6.10.1, 6.10.3.
- Reserved identifiers: C11 7.1.3.
- `#pragma once`: GCC manual ("Once-Only Headers" in the C preprocessor manual).
- Module 2 exercise 1: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
