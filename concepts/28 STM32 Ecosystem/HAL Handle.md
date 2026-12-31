---
tags: [concept, stm32, group-software]
status: seed
---
# HAL Handle

## The idea
The struct (UART_HandleTypeDef, TIM_HandleTypeDef) holding a peripheral instance's configuration and state.

## Why it matters
A HAL handle bundles one peripheral instance's base address (`Instance`), its configuration (`Init`) and run-time state (state, error code, buffer pointers, lock). Every HAL call takes it, and HAL's interrupt handlers use it to know where a transfer is up to.

## In our designs
- CubeMX declares handles like `UART_HandleTypeDef huart2;` in `main.c`; use `extern` to reach them from other files.
- The handle must stay alive (global or static) while an `_IT` or `_DMA` transfer is running.

## Related
- [[HAL (Hardware Abstraction Layer)]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What three kinds of information does a HAL handle hold?
- Why would a handle declared as a local variable break an interrupt-driven transfer?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

