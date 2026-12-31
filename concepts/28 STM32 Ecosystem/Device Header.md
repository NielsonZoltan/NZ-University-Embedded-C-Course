---
tags: [concept, stm32, group-software]
status: seed
---
# Device Header

## The idea
stm32l412xx.h: CMSIS register structs, bit definitions and IRQ numbers for the chip.

## Why it matters
The device header turns RM0394's register tables into C: a struct per peripheral (`GPIO_TypeDef`), a pointer per instance (`GPIOA`), bit masks (`GPIO_MODER_MODE5_Msk`) and IRQ numbers (`USART2_IRQn`). Bare-metal register code in this course is written against it, and HAL and LL use it underneath.

## In our designs
- Include `stm32l4xx.h` with `STM32L412xx` defined (CubeIDE sets it); that pulls in `stm32l412xx.h` and `core_cm4.h`.
- Use the `_Pos`/`_Msk` macros rather than magic numbers: `GPIOA->MODER &= ~GPIO_MODER_MODE5_Msk;`.

## Related
- [[CMSIS]]
- [[Memory-Mapped Register]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What do `GPIOA`, `GPIO_TypeDef` and `GPIO_MODER_MODE5_Msk` each stand for in the device header?
- Which preprocessor symbol selects the right device header for the STM32L412?

## My notes


## Sources
- Arm, *CMSIS-Core (Cortex-M)* documentation, 'Device Header File'.
- ST RM0394, *STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual*.

