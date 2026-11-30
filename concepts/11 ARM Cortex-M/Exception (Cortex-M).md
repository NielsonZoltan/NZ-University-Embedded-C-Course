---
tags: [concept, cortex-m, group-exceptions]
status: seed
---
# Exception (Cortex-M)

## The idea
Reset, NMI, faults, SVCall, PendSV, SysTick and external interrupts, each with a vector and a priority.

On a Cortex-M, "exception" is the umbrella word for anything that makes the CPU stop what it's
doing and run a handler. Interrupts from peripherals are one kind.

| # | Exception | Priority | What triggers it |
|---|---|---|---|
| 1 | Reset | −3 (fixed, highest) | Power-on, reset pin, software reset |
| 2 | NMI | −2 (fixed) | Non-maskable interrupt (on STM32: clock security system, some RAM parity errors) |
| 3 | [[HardFault]] | −1 (fixed) | Faults that can't be handled elsewhere |
| 4-6 | MemManage, BusFault, UsageFault | configurable | MPU violation, bad bus access, bad instruction / divide by zero (if enabled) |
| 11 | SVCall | configurable | `SVC` instruction (RTOS system calls) |
| 14 | PendSV | configurable | Software request; RTOSes switch tasks here |
| 15 | [[SysTick]] | configurable | Core timer |
| 16+ | IRQ0, IRQ1, ... | configurable | Peripherals via the [[NVIC]] |

When one is taken, the hardware itself pushes eight registers (R0-R3, R12, LR, PC, xPSR) onto
the stack, loads the handler address from the [[Vector Table]], and puts a special value
(EXC_RETURN, like `0xFFFFFFF9`) in LR. Returning from the handler with that value unstacks
everything. That's why a handler can be an ordinary C function.

Lower priority **number** = more urgent. A more urgent exception can interrupt (preempt) a less
urgent handler: nesting.

## Why it matters
- Understanding the stacking explains how [[HardFault Analysis]] recovers the faulting PC.
- Priorities decide which handler waits for which, and an RTOS relies on SVCall, PendSV and
  SysTick having the right priorities.

## In our designs
- In CubeMX-generated code all the handlers live in `stm32l4xx_it.c` (`HardFault_Handler`,
  `SysTick_Handler`, `EXTI15_10_IRQHandler`...).
- Module 4 configures the priority of TIM2 and EXTI interrupts in CubeMX's NVIC tab.
- IRQ numbers for the L412 are in [[STM32L412 Interrupt List]].

## Related
- [[Vector Table]]
- [[NVIC]]
- [[ARM Cortex-M - Index]]

## Check yourself
- Which registers does the hardware stack on exception entry, and why does that let handlers be plain C?
- Priority 1 and priority 5 interrupts are both pending. Which runs first?
- What's the difference between an exception and an interrupt on Cortex-M?

## My notes


## Sources
- Exception types, numbers, priorities, stacking and EXC_RETURN: PM0214, "Exception model"; ARMv7-M Architecture Reference Manual (ARM DDI 0403).
- STM32 NMI sources: RM0394 (clock security system, SRAM2 parity).
