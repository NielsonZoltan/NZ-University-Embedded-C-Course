---
tags: [concept, rtos, group-concepts]
status: seed
---
# Tickless Idle

## The idea
Stopping the tick when nothing is due so the chip can sleep longer.

## Why it matters
A 1 kHz tick wakes the CPU 1,000 times a second even when there is nothing to do, which ruins sleep current. Tickless idle stops the tick when no task is due soon, sleeps until the next deadline or interrupt, then corrects the tick count.

## In our designs
- Enable with `configUSE_TICKLESS_IDLE` 1; the kernel enters it when idle for at least `configEXPECTED_IDLE_TIME_BEFORE_SLEEP` ticks.
- The built-in Cortex-M version reprograms SysTick and uses WFI (Sleep mode). SysTick stops in Stop modes, so deeper sleep needs your own `portSUPPRESS_TICKS_AND_SLEEP()` with an LPTIM (`configUSE_TICKLESS_IDLE` 2).

## Related
- [[Low-Power Modes]]
- [[RTOS Tick]]
- [[RTOS - Index]]

## Check yourself
- Why doesn't the default tickless implementation reach Stop mode on an STM32L4?
- What does the kernel have to correct when it wakes from tickless sleep?

## My notes


## Sources
- FreeRTOS.org, 'Low Power Support' (tickless idle) documentation page.

