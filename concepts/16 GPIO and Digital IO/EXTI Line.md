---
tags: [concept, gpio, group-external-interrupts]
status: seed
---
# EXTI Line

## The idea
One input of the EXTI: lines 0-15 come from pins with that number on any port, chosen in SYSCFG.

EXTI line *n* (for *n* = 0..15) is fed from pin *n* of **one** port: PA*n*, PB*n*, PC*n* and so on.
A multiplexer in the [[System Configuration Controller|SYSCFG]] picks which port, using a 4-bit field
per line in `SYSCFG_EXTICR1`..`EXTICR4` (four lines per register). Code 0 selects port A, 1 port B,
2 port C, and so on; the reference manual lists the codes, including the one for port H.

```c
// Route PA12 to EXTI line 12: EXTICR4 holds lines 12-15, line 12 is bits 3:0
RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN;                    // SYSCFG clock first
SYSCFG->EXTICR[3] = (SYSCFG->EXTICR[3] & ~(0xFu << 0)) | (0u << 0);   // 0 = port A
```

(In CMSIS the four registers are `EXTICR[0]`..`EXTICR[3]`.)

## Why it matters
- **One pin per line number.** PA12 and PB12 can't both have EXTI interrupts, because both need
  line 12. Pin planning for interrupt inputs means giving them different pin numbers, not just
  different ports.
- Choosing the port needs the SYSCFG clock; without it the write is ignored and the line stays on
  its reset value (port A).
- The line number also decides the NVIC vector, and lines 5-9 and 10-15 share vectors, so picking
  pin numbers 0-4 gives an interrupt its own handler.

## In our designs
- Module 3: the button on PA12 uses line 12, port A (code 0) in `SYSCFG_EXTICR4`. CubeMX writes this
  in `HAL_GPIO_Init()` when the pin's mode is `GPIO_EXTI12`, and enables the SYSCFG clock in
  `HAL_MspInit()`.
- Module 4's LL example enables the SYSCFG clock with
  `LL_APB2_GRP1_EnableClock(LL_APB2_GRP1_PERIPH_SYSCFG)`.

## Related
- [[EXTI]]
- [[System Configuration Controller]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which register and bits select the port for EXTI line 6?
- Can PA3 and PC3 both trigger separate interrupts? Why or why not?
- Your EXTI on PB5 fires when you touch PA5 instead. What did you forget?

## My notes


## Sources
- GPIO-to-EXTI mapping: RM0394, EXTI section ("External interrupt/event line mapping") and SYSCFG
  section ("SYSCFG external interrupt configuration register 1-4"); field layout in
  [[STM32L412 SYSCFG]] (from `STM32L412.svd`).
- `SYSCFGEN` in `RCC_APB2ENR`: [[RCC_APB2ENR]].
- Module 4 LL example: [04_timers_interrupts/examples/led_toggle_ll.c](../../04_timers_interrupts/examples/led_toggle_ll.c)
