---
tags: [reference, function, hal, module-cortex]
status: stub
gen: 43cbccb02e69
---
# HAL_SYSTICK_Config

**Initialize the System Timer with interrupt enabled and start the System Tick Timer (SysTick): Counter is in free running mode to generate periodic interrupts.**

```c
uint32_t HAL_SYSTICK_Config(uint32_t TicksNumb);
```

## Parameters
- `TicksNumb`: : Specifies the ticks Number of ticks between two interrupts.

## Returns
status: - 0 Function succeeded. - 1 Function failed.

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
