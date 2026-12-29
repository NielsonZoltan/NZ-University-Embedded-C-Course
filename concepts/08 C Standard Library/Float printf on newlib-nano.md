---
tags: [concept, c-library, group-formatted-i-o]
status: seed
---
# Float printf on newlib-nano

## The idea
newlib-nano's printf leaves out %f unless you link with -u _printf_float.

## Why it matters
newlib-nano drops floating-point formatting from `printf` and `scanf` to save several kilobytes of flash. Without the extra link option, `%f` prints nothing or garbage and no error is reported.

## In our designs
- In STM32CubeIDE: Project Properties > C/C++ Build > Settings > MCU Settings > *Use float with printf from newlib-nano* adds `-u _printf_float`.
- A `float` argument is promoted to `double`, so printing a float pulls in software double-precision code even on the L412's single-precision FPU. Printing scaled integers (`%ld.%02ld`) avoids it.

## Related
- [[newlib-nano]]
- [[C Standard Library - Index]]

## Check yourself
- Your `printf("%.2f", v)` prints an empty field on the board. What do you check first?
- Why does printing a `float` still use double-precision code?

## My notes


## Sources
- `-u _printf_float` / `-u _scanf_float`: GNU Arm Embedded Toolchain `readme.txt`, newlib-nano section (general practice, not checked against this toolchain version).
- Default argument promotion of `float` to `double`: ISO/IEC 9899:2011 (C11) 6.5.2.2 paragraph 6-7.
