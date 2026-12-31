---
tags: [concept, rtos, group-freertos]
status: seed
---
# Embedded Linux

## The idea
Linux on a microprocessor: a full OS, not real-time by default.

## Why it matters
The other end of the OS range from an RTOS: Linux needs an MMU and tens of megabytes of RAM, so it runs on application processors (Cortex-A), not on microcontrollers like the STM32L4. You get networking, file systems and drivers for free, but boot takes seconds and timing is not bounded unless you use PREEMPT_RT or hand the hard real-time part to a companion MCU core.

## In our designs
- Out of reach for the NUCLEO-L412KB (Cortex-M4, 40 KB SRAM, no MMU).
- A common split: Linux on a Cortex-A core for UI and networking, with a Cortex-M core (STM32MP1 style) running the real-time control loop.

## Related
- [[Microprocessor]]
- [[RTOS - Index]]

## Check yourself
- Why can't Linux run on a Cortex-M4 like the STM32L412?
- When would you pair a Linux processor with a microcontroller rather than use either alone?

## My notes


## Sources
- Simmonds, *Mastering Embedded Linux Programming*, 3rd ed., ch. 1 (starting out) and ch. 21 (real-time programming).

