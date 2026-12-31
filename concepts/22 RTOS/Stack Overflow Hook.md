---
tags: [concept, rtos, group-freertos]
status: seed
---
# Stack Overflow Hook

## The idea
A FreeRTOS callback called when a task's stack overflow is detected.

## Why it matters
Each task has a fixed-size stack, and overflowing it silently corrupts whatever sits next in RAM, usually another task's control block, causing crashes far from the cause. The hook catches many overflows close to when they happen, during development.

## In our designs
- `configCHECK_FOR_STACK_OVERFLOW` 1 checks the stack pointer when a task is switched out; 2 also checks that the last 16 bytes still hold the fill pattern.
- Define `void vApplicationStackOverflowHook(TaskHandle_t task, char *name)` and stop there with a breakpoint or error trap.
- It can miss overflows that skip past the pattern; also check `uxTaskGetStackHighWaterMark()`.

## Related
- [[Task Stack]]
- [[RTOS - Index]]

## Check yourself
- Why can a stack overflow show up as a crash in a different task?
- What can method 2 catch that method 1 misses?

## My notes


## Sources
- FreeRTOS.org, 'Stack Usage and Stack Overflow Checking' documentation page.
- FreeRTOS.org, 'Hook Functions' documentation page.

