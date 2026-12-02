---
tags: [concept, cortex-m, group-core-peripherals]
status: seed
---
# NVIC

## The idea
Nested Vectored Interrupt Controller: enables, prioritises and pends interrupts.

The NVIC is part of the Cortex-M core and sits between the peripherals' interrupt lines and the
CPU. For each interrupt (IRQ) it keeps:
- **Enable** bit (`ISER` to set, `ICER` to clear).
- **Pending** bit: the request has arrived but hasn't been serviced yet (`ISPR`/`ICPR`).
- **Active** bit: its handler is running (or was preempted).
- **Priority** (`IPR`): on STM32 only the top 4 bits are implemented, so 16 levels, 0 = most urgent.

"Nested": a higher-priority interrupt can preempt a running lower-priority handler. "Vectored":
the NVIC hands the CPU the handler address directly from the [[Vector Table]], with no software
dispatch.

An interrupt reaches the CPU only if **all** are true: the peripheral's own interrupt-enable bit
is set (e.g. TIM2 `DIER.UIE`), the peripheral raised its flag, the NVIC line is enabled, its
priority beats whatever's running, and interrupts aren't masked globally (PRIMASK).

```c
NVIC_SetPriority(TIM2_IRQn, 5);
NVIC_EnableIRQ(TIM2_IRQn);
// HAL equivalents: HAL_NVIC_SetPriority(TIM2_IRQn, 5, 0); HAL_NVIC_EnableIRQ(TIM2_IRQn);
```

## Why it matters
"My interrupt never fires" is almost always one of the conditions above missing. Check them in
order. And "my handler runs forever" usually means the peripheral flag wasn't cleared, so the
interrupt is immediately pending again.

Priority grouping splits the 4 bits into preempt priority and sub-priority; HAL defaults to
`NVIC_PRIORITYGROUP_4` (all preempt, no sub-priority).

## In our designs
- Module 3 task 2: "Enable the EXTI line interrupt for your pin in NVIC settings". Module 4 does
  the same for TIM2.
- Keep `SysTick` at a priority that lets `HAL_Delay()` work. Calling `HAL_Delay` inside an ISR of
  equal or higher priority than SysTick hangs forever.
- NVIC registers have reference notes under [[Cortex-M4 NVIC]].

## Related
- [[Interrupt Priority]]
- [[Cortex-M4 NVIC]]
- [[__NVIC_EnableIRQ]]
- [[ARM Cortex-M - Index]]

## Check yourself
- List every condition that must hold for a TIM2 update interrupt to run its handler.
- Why does forgetting to clear a peripheral's flag make the CPU appear stuck?
- How many priority levels does the STM32L412 have, and which number is most urgent?

## My notes


## Sources
- NVIC registers and behaviour: PM0214, "Nested vectored interrupt controller (NVIC)"; 4 priority bits on STM32L4: `__NVIC_PRIO_BITS` in ST `stm32l412xx.h`.
- CMSIS-Core NVIC functions: `core_cm4.h`, see [[CMSIS-Core Functions Index]].
- Module 4: [04_timers_interrupts/README.md](../../04_timers_interrupts/README.md)
