---
tags: [concept, stm32, group-software]
status: seed
---
# LL (Low-Layer) Drivers

## The idea
ST's thin inline functions over the registers (LL_GPIO_SetOutputPin): fast and small.

## Why it matters
LL functions are `static inline` wrappers around one or a few register accesses, so they compile to almost the same code as writing the register yourself, but with readable names. No handles, no state, no callbacks: you get speed and size, and you handle sequencing and interrupts yourself.

## In our designs
- `LL_GPIO_SetOutputPin(GPIOB, LL_GPIO_PIN_3)` writes BSRR, the same as `GPIOB->BSRR = GPIO_BSRR_BS3;`.
- Enable with the `USE_FULL_LL_DRIVER` define for the init functions; the inline ones need only the header.

## Related
- [[LL Drivers Index]]
- [[HAL vs LL vs CMSIS]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What does an LL function usually compile down to?
- What do you give up by using LL instead of HAL?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

