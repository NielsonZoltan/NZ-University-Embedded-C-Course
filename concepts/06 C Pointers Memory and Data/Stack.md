---
tags: [concept, c-memory, group-memory-regions]
status: seed
---
# Stack

## The idea
Memory for local variables and return addresses, growing and shrinking with function calls.

Each function call pushes a [[Stack Frame]]: saved registers, the return address, and the
function's local variables. Returning pops it. On ARM Cortex-M the stack grows **downwards** from
the top of RAM, and the stack pointer register (SP) always points at the last thing pushed.

```c
void f(void) {
    uint8_t buf[256];   // 256 bytes of stack while f runs
    g();                // g's frame goes below f's
}                       // all of it gone on return
```

Two consequences:
- Locals vanish on return. Returning a pointer to a local is a dangling pointer.
- Locals aren't initialised: they hold whatever the last frame left there.

## Why it matters
An MCU has a fixed, small stack (often 1-8 KB) and nothing stops it overflowing: it silently
grows down into `.bss`/heap and corrupts variables, then the program crashes somewhere unrelated.
Big local arrays, deep call chains, recursion and `printf` (which uses a lot of stack) are the
usual causes. Interrupts push their frames on the stack too, at any moment.

## In our designs
- The stack size is set in the linker script (`_Min_Stack_Size` in CubeIDE's
  `STM32L412KBUx_FLASH.ld`), and the initial SP is the first word of the [[Vector Table]].
- Module 7 task 3 prints the stack and heap boundaries from linker symbols.
- GCC's `-fstack-usage` writes each function's frame size to a `.su` file; CubeIDE shows it in the
  Static Stack Analyzer.
- Cortex-M has two stack pointers, MSP and PSP. Bare-metal code uses MSP only; an RTOS gives each
  [[Task]] its own stack on PSP.

## Related
- [[Stack Frame]]
- [[Stack Overflow]]
- [[Main Stack Pointer]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- Why is `char *f(void) { char s[8] = "hi"; return s; }` a bug?
- On the STM32, which direction does the stack grow and where does it start?
- Name three things that can make an embedded stack overflow.

## My notes


## Sources
- Full-descending stack and MSP/PSP: PM0214 (STM32 Cortex-M4 programming manual), core registers section.
- Object lifetime of automatic variables: ISO/IEC 9899:2011 (C11) 6.2.4 paragraphs 5-6.
- Module 7: [07_linker_startup/README.md](../../07_linker_startup/README.md)
