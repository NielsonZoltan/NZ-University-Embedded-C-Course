---
tags: [concept, stm32, group-software]
status: seed
---
# HAL Callbacks

## The idea
Weak functions like HAL_UART_RxCpltCallback that you override to handle events.

## Why it matters
HAL's interrupt handlers do the register work, then call a weak callback such as `HAL_UART_RxCpltCallback` or `HAL_GPIO_EXTI_Callback`. You write a function with the same name and the linker uses yours instead of the empty default. This is where your code reacts to events, and it runs in interrupt context.

## In our designs
- Check which instance fired: `if (huart->Instance == USART2) ...`, because one callback serves every UART.
- Keep callbacks short: they run inside the ISR, so set a flag or queue data and do the work in the main loop.
- A misspelled callback name compiles fine and silently never runs.

## Related
- [[Weak Symbol]]
- [[Callback]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why does a misspelled HAL callback compile without errors?
- Two UARTs use `HAL_UART_RxCpltCallback`. How does the callback tell them apart?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

