---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Max Syscall Interrupt Priority

## The idea
In FreeRTOS on Cortex-M, interrupts above this priority must not call RTOS functions.

## Why it matters
The FreeRTOS Cortex-M port enters critical sections by writing BASEPRI instead of disabling all interrupts. Interrupts more urgent than the limit are never masked, so they get no added latency, but they can't call any RTOS function. Getting this wrong is the most common cause of random hard faults in FreeRTOS on Cortex-M.

## In our designs
- The NUCLEO-L412KB has 4 priority bits (0 to 15, 0 most urgent). CubeMX's default `configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY` is 5: ISRs at 0 to 4 must not use the API; 5 to 15 may.
- `configMAX_SYSCALL_INTERRUPT_PRIORITY` is the same value shifted into the top bits: `5 << (8 - 4)`.
- Remember NVIC numbering is backwards from FreeRTOS task priorities: a lower NVIC number is more urgent.

## Related
- [[BASEPRI]]
- [[Interrupt Priority]]
- [[RTOS - Index]]

## Check yourself
- An ISR at NVIC priority 2 calls `xSemaphoreGiveFromISR`. Is that allowed with the default CubeMX settings? Why not?
- Why does FreeRTOS use BASEPRI rather than `__disable_irq()` for critical sections?

## My notes


## Sources
- FreeRTOS.org, 'Running the RTOS on a ARM Cortex-M Core' documentation page (interrupt priorities).
- ST PM0214, *STM32 Cortex-M4 MCUs and MPUs programming manual*, sec. 4.3 (NVIC) and 2.1.3 (BASEPRI).

