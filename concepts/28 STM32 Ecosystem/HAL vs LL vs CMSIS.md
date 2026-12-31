---
tags: [concept, stm32, group-software]
status: seed
---
# HAL vs LL vs CMSIS

## The idea
CMSIS: ARM's core and register definitions. LL: thin ST register wrappers. HAL: high-level ST API. Mixable in one project.

## Why it matters
Three layers you can mix: CMSIS (Arm) gives the core functions (`NVIC_EnableIRQ`, `__WFI`) and the device header's register structs; LL gives thin, inline ST functions that are close to one register write each; HAL gives whole operations with state and callbacks. Pick per peripheral: HAL for convenience, LL or registers where size or speed matter.

## In our designs
- A common mix: HAL for setup and the USB stack, LL or direct registers in a fast ISR.
- CubeMX can generate HAL or LL per peripheral (Project Manager, Advanced Settings).

## Related
- [[CMSIS]]
- [[HAL (Hardware Abstraction Layer)]]
- [[LL (Low-Layer) Drivers]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Which layer would you use in a 100 kHz ISR, and why?
- Can HAL and LL be used in the same project? On the same peripheral?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.
- Arm, *CMSIS-Core (Cortex-M)* documentation, 'Device Header File'.

