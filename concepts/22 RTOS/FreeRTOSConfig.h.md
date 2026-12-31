---
tags: [concept, rtos, group-freertos]
status: seed
---
# FreeRTOSConfig.h

## The idea
The configuration header for FreeRTOS: tick rate, priorities, heap size, features.

## Why it matters
Every kernel option lives here: tick rate, number of priorities, heap size, which features are compiled in, interrupt priority limits and debug checks. Most RTOS bugs that look strange (asserts in the port, ISRs that crash the scheduler, out-of-memory at start-up) come back to a value in this file.

## In our designs
- Key lines: `configTICK_RATE_HZ`, `configMAX_PRIORITIES`, `configMINIMAL_STACK_SIZE` (words), `configTOTAL_HEAP_SIZE`, `configCHECK_FOR_STACK_OVERFLOW`, `configUSE_TIMERS`, `configSUPPORT_STATIC_ALLOCATION`, `configASSERT`.
- On STM32 `configPRIO_BITS` is 4; `configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY` sets which interrupts may call the API ([[Max Syscall Interrupt Priority]]).
- CubeMX regenerates this file: change settings in CubeMX or inside the USER CODE sections, or the edit is lost.

## Related
- [[FreeRTOS]]
- [[RTOS - Index]]

## Check yourself
- Which setting would you change to get a 100 Hz tick, and what else changes when you do?
- Why do edits outside the USER CODE blocks of a CubeMX-generated FreeRTOSConfig.h disappear?

## My notes


## Sources
- FreeRTOS.org, 'Customisation' (FreeRTOSConfig.h) documentation page.

