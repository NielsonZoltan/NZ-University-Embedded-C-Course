---
tags: [concept, stm32, group-software]
status: seed
---
# HAL Utilities

## The idea
HAL core functions: HAL_Init, HAL_Delay, HAL_GetTick, HAL_IncTick.

## Why it matters
The HAL core gives the time base every driver relies on: `HAL_Init` sets up flash prefetch, NVIC grouping and the 1 ms tick; `HAL_IncTick` (called from the tick interrupt) counts milliseconds; `HAL_GetTick` reads the count; `HAL_Delay` spins on it. All HAL timeouts depend on that tick running.

## In our designs
- By default the tick is SysTick, incremented in `SysTick_Handler`; if interrupts are off or the tick ISR is blocked, HAL timeouts never expire.
- Non-blocking delay: `if (HAL_GetTick() - start >= 500) { ... }` (the unsigned subtraction survives wrap-around).

## Related
- [[HAL Tick]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why can `HAL_Delay` hang when called from an ISR of equal or higher priority than SysTick?
- Why does `HAL_GetTick() - start >= period` still work after the tick counter wraps?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

