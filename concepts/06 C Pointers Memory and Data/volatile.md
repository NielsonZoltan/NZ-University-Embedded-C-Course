---
tags: [concept, c-memory, group-storage]
status: seed
---
# volatile

## The idea
The value may change outside the program's control, so every access must really happen. For hardware registers and data shared with ISRs.

Normally the compiler assumes only your code changes a variable, so it may keep it in a CPU
register, merge reads, or delete writes it thinks are pointless. `volatile` forbids that: every
read in the source is a real load from memory, every write a real store, in program order
relative to other volatile accesses.

```c
static volatile bool button_pressed;      // written by the ISR

void HAL_GPIO_EXTI_Callback(uint16_t pin) { button_pressed = true; }

int main(void) {
    while (!button_pressed) { }           // without volatile, -O2 may turn this into while(1)
}
```

## Why it matters
Two places need it:
1. **Hardware registers**: a status flag changes because hardware changed it, and a write to a
   data register has a side effect even if you never read it back.
2. **Variables shared between an ISR and the main loop** (or two tasks).

What `volatile` does **not** do:
- It doesn't make anything [[Atomic Operation|atomic]]: `count++` on a volatile is still
  load-add-store and an interrupt can land in the middle ([[Race Condition]]).
- It doesn't order non-volatile accesses around it, or flush caches, or replace memory barriers.

Bugs that appear only with optimisation on (`-O2`) but not in a debug build (`-O0`) are often a
missing `volatile`.

## In our designs
- Every register in the ST headers is declared `__IO uint32_t`, where `__IO` is `volatile`.
- The ring buffer in Module 2 exercise 6 has `volatile` indexes because the ISR writes `head` and
  the main loop writes `tail`.
- On cores with a data cache (like the Cortex-M55 in the STM32N6), DMA buffers also need cache
  maintenance; `volatile` alone isn't enough there. The STM32L412's Cortex-M4 has no data cache.

## Related
- [[Memory-Mapped Register]]
- [[Interrupt Service Routine]]
- [[Compiler Optimisation]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- Why might `while (!flag) {}` loop forever at `-O2` if `flag` isn't volatile?
- Does `volatile uint32_t count; count++;` in main and in an ISR need anything else? What?
- Why is every peripheral register volatile?

## My notes


## Sources
- `volatile` semantics: ISO/IEC 9899:2011 (C11) 6.7.3 paragraph 7 and 5.1.2.3 (program execution).
- `__IO` definition: CMSIS `core_cm4.h`.
- Level 3 checklist item: [SKILLS_CHECKLIST.md](../../SKILLS_CHECKLIST.md)
