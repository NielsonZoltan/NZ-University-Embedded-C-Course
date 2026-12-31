---
tags: [concept, stm32, group-software]
status: seed
---
# HAL MSP Callbacks

## The idea
HAL_xxx_MspInit: user hooks that set up clocks, pins and interrupts for a peripheral.

## Why it matters
HAL splits peripheral setup in two: `HAL_UART_Init` configures the peripheral itself, then calls `HAL_UART_MspInit` for the board-level parts: enable the peripheral clock, set the pins to their alternate function, enable the NVIC interrupt. CubeMX writes these into `stm32l4xx_hal_msp.c`.

## In our designs
- When a peripheral 'does nothing' after init, check its MspInit: missing clock enable or wrong AF number are the usual causes.
- MSP stands for MCU Support Package.

## Related
- [[HAL (Hardware Abstraction Layer)]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What three things does a typical `HAL_xxx_MspInit` do?
- In which generated file do the MSP callbacks live?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.
- ST UM1718, *STM32CubeMX for STM32 configuration and initialization C code generation*.

