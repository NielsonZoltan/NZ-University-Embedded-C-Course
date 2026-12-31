---
tags: [concept, stm32, group-software]
status: seed
---
# HAL (Hardware Abstraction Layer)

## The idea
ST's high-level, portable peripheral API (HAL_GPIO_WritePin, HAL_UART_Transmit). Easy, but larger and slower.

## Why it matters
HAL gets a peripheral working fast, with the same calls across STM32 families, and CubeMX generates code for it. The price is code size, speed and hidden behaviour: HAL functions do checks, locking and state tracking you didn't ask for, so it pays to know what the registers underneath do.

## In our designs
- Module 8 compares HAL, LL and CMSIS; reading the registers a HAL call touches (RM0394) shows what it really does.
- Always check the returned [[HAL Status]].

## Related
- [[HAL Drivers Index]]
- [[HAL vs LL vs CMSIS]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Name two costs of using HAL instead of registers.
- Why read the registers a HAL call touches?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

